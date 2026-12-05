"""Run public network probes on temporary EC2 instances and save results locally."""

from __future__ import annotations

import argparse
import json
import math
import signal
import subprocess
import tarfile
import tempfile
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

from .compare import _load_result, _rank_rows, _write_comparison


REGIONS = {
    "eu-west-1": ("dublin", 0.0184),
    "us-east-2": ("ohio", 0.0168),
    "us-east-1": ("virginia", 0.0168),
    "eu-central-1": ("frankfurt", 0.0192),
    "ap-northeast-1": ("tokyo", 0.0216),
    "eu-south-2": ("madrid", 0.0184),
    "eu-central-2": ("zurich", 0.0211),
    "eu-north-1": ("stockholm", 0.0172),
}
EUROPE_REGIONS = {
    "eu-west-1": "dublin",
    "eu-south-2": "madrid",
    "eu-central-2": "zurich",
    "eu-north-1": "stockholm",
}
BUCKET_REGION = "eu-west-1"
INSTANCE_TYPE = "t4g.small"
AMI_PARAMETER = "/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-arm64"
OUTPUT_FILES = {"summary.json", "config.json", "report.md", "samples.jsonl", "bootstrap.log"}


def aws(*args, region=BUCKET_REGION, timeout=40):
    command = ["aws", *args, "--region", region, "--output", "json", "--no-cli-pager",
               "--cli-connect-timeout", "6", "--cli-read-timeout", "12"]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired as error:
        raise RuntimeError(f"{args[0]} {args[1]} timed out") from error
    if result.returncode:
        detail = result.stderr.strip().split("Encoded authorization failure message:", 1)[0].strip()
        raise RuntimeError(detail or f"{args[:2]} exited {result.returncode}")
    return result.stdout.strip()


def aws_json(*args, **kwargs):
    return json.loads(aws(*args, **kwargs))


def retry(operation, attempts=8, delay=5):
    for attempt in range(attempts):
        try:
            return operation()
        except (RuntimeError, subprocess.TimeoutExpired):
            if attempt == attempts - 1:
                raise
            time.sleep(delay)


def setup(name, work):
    bundle = work / "source.tar.gz"
    package_dir = Path(__file__).resolve().parent
    with tarfile.open(bundle, "w:gz") as archive:
        for path in package_dir.glob("*.py"):
            archive.add(path, arcname=f"network_benchmark/{path.name}")
    aws(
        "s3api", "create-bucket", "--bucket", name,
        "--create-bucket-configuration", f"LocationConstraint={BUCKET_REGION}",
    )
    aws(
        "s3api", "put-public-access-block", "--bucket", name,
        "--public-access-block-configuration",
        "BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true",
    )
    aws("s3", "cp", str(bundle), f"s3://{name}/source.tar.gz", "--only-show-errors")
    trust = {
        "Version": "2012-10-17",
        "Statement": [{"Effect": "Allow", "Principal": {"Service": "ec2.amazonaws.com"},
                       "Action": "sts:AssumeRole"}],
    }
    access = {
        "Version": "2012-10-17",
        "Statement": [
            {"Effect": "Allow", "Action": "s3:GetObject", "Resource": f"arn:aws:s3:::{name}/source.tar.gz"},
            {"Effect": "Allow", "Action": "s3:PutObject", "Resource": f"arn:aws:s3:::{name}/results/*"},
        ],
    }
    aws("iam", "create-role", "--role-name", name, "--assume-role-policy-document", json.dumps(trust))
    aws("iam", "put-role-policy", "--role-name", name, "--policy-name", "benchmark-artifacts",
        "--policy-document", json.dumps(access))
    aws("iam", "create-instance-profile", "--instance-profile-name", name)
    aws("iam", "add-role-to-instance-profile", "--instance-profile-name", name, "--role-name", name)


def bootstrap(name, region, minutes, start_epoch=None):
    city = EUROPE_REGIONS.get(region) or REGIONS[region][0]
    label = city + "-t4g-small"
    wait = ""
    if start_epoch is not None:
        wait = f'while [ "$(date +%s)" -lt {int(start_epoch)} ]; do sleep 1; done'
    return f"""#!/bin/bash
set -euo pipefail
systemd-run --unit=pmnetbench-time-limit --on-active=45m /usr/sbin/shutdown -h now
work=$(mktemp -d)
cd "$work"
mkdir results
export AWS_DEFAULT_REGION={BUCKET_REGION}
export AWS_MAX_ATTEMPTS=5
exec 3>&1
exec >results/bootstrap.log 2>&1
finish() {{
    rc=$?
    set +e
    run=$(find results -mindepth 1 -maxdepth 1 -type d | head -n 1)
    files=(bootstrap.log)
    if [ -n "$run" ]; then
        for file in summary.json config.json report.md samples.jsonl; do
            if [ -f "$run/$file" ]; then
                cp "$run/$file" results/ && files+=("$file")
            fi
        done
    fi
    echo "Benchmark exit status: $rc"
    tar -czf result.tar.gz -C results "${{files[@]}}"
    for attempt in 1 2 3 4 5; do
        aws s3 cp result.tar.gz s3://{name}/results/{region}.tar.gz --only-show-errors && break
        sleep 10
    done
}}
trap finish EXIT
if ! command -v aws >/dev/null; then dnf install -y awscli-2; fi
for attempt in 1 2 3 4 5 6; do
    aws s3 cp s3://{name}/source.tar.gz source.tar.gz --only-show-errors && break
    sleep 10
done
tar -xzf source.tar.gz
echo "pmnetbench: source downloaded" >&3
dnf install -y python3.12 python3.12-pip
python3.12 -m venv .venv
.venv/bin/python -m pip install --disable-pip-version-check 'websockets==15.0.1'
{wait}
echo "pmnetbench: measurement started" >&3
timeout --signal=TERM --kill-after=30s {math.ceil(minutes * 60) + 120}s \
    .venv/bin/python -u -m network_benchmark --hours {minutes / 60:.8f} \
    --interval 5 --node-label {label} --output results --public
"""


def launch(name, region, minutes, work, state, start_epoch=None):
    subnets = aws_json(
        "ec2", "describe-subnets", "--filters", "Name=default-for-az,Values=true",
        region=region,
    )["Subnets"]
    offerings = aws_json(
        "ec2", "describe-instance-type-offerings", "--location-type", "availability-zone",
        "--filters", f"Name=instance-type,Values={INSTANCE_TYPE}", region=region,
    )["InstanceTypeOfferings"]
    zones = {row["Location"] for row in offerings}
    subnet = next(row for row in subnets if row["MapPublicIpOnLaunch"] and row["AvailabilityZone"] in zones)
    ami = aws_json("ssm", "get-parameter", "--name", AMI_PARAMETER, region=region)["Parameter"]["Value"]
    group = aws_json(
        "ec2", "create-security-group", "--group-name", name, "--description", "Temporary public network benchmark",
        "--vpc-id", subnet["VpcId"], region=region,
    )["GroupId"]
    state["security_group_id"] = group
    nic = [{"DeviceIndex": 0, "SubnetId": subnet["SubnetId"], "Groups": [group],
            "AssociatePublicIpAddress": True, "DeleteOnTermination": True}]
    disks = [{"DeviceName": "/dev/xvda", "Ebs": {"VolumeType": "gp3", "VolumeSize": 8,
             "Encrypted": True, "DeleteOnTermination": True}}]
    script = work / f"{region}.sh"
    script.write_text(bootstrap(name, region, minutes, start_epoch), encoding="utf-8")
    tags = [{"ResourceType": kind, "Tags": [{"Key": "BenchRun", "Value": name}]}
            for kind in ("instance", "volume")]
    data = retry(lambda: aws_json(
        "ec2", "run-instances", "--image-id", ami, "--instance-type", INSTANCE_TYPE,
        "--count", "1", "--client-token", f"{name}-{region}", "--user-data", f"file://{script}",
        "--iam-instance-profile", f"Name={name}", "--network-interfaces", json.dumps(nic),
        "--block-device-mappings", json.dumps(disks), "--tag-specifications", json.dumps(tags),
        "--metadata-options", "HttpTokens=required,HttpPutResponseHopLimit=1",
        "--credit-specification", "CpuCredits=standard", "--instance-initiated-shutdown-behavior", "terminate",
        region=region,
    ), attempts=4, delay=10)["Instances"][0]
    state.update(instance_id=data["InstanceId"], zone=subnet["AvailabilityZone"], launch_time=data["LaunchTime"])
    print(f"{region}: launched {data['InstanceId']}", flush=True)


def collect(name, region, output):
    target = output / (REGIONS[region][0] + "-t4g-small")
    target.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        bundle = Path(work) / "result.tar.gz"
        aws("s3", "cp", f"s3://{name}/results/{region}.tar.gz", str(bundle), "--only-show-errors")
        with tarfile.open(bundle, "r:gz") as archive:
            for member in archive:
                filename = member.name.removeprefix("./")
                if member.isfile() and filename in OUTPUT_FILES:
                    with archive.extractfile(member) as source, (target / filename).open("wb") as dest:
                        dest.write(source.read())
    return target


def cleanup(name, region, state):
    def instances():
        return aws_json(
            "ec2", "describe-instances", "--filters", f"Name=tag:BenchRun,Values={name}", region=region,
        )["Reservations"]

    ids = {row["InstanceId"] for reservation in instances() for row in reservation["Instances"]
           if row["State"]["Name"] != "terminated"}
    if state.get("instance_id"):
        ids.add(state["instance_id"])
    if ids:
        aws("ec2", "terminate-instances", "--instance-ids", *sorted(ids), region=region)
        aws("ec2", "wait", "instance-terminated", "--instance-ids", *sorted(ids), region=region, timeout=180)
    groups = aws_json(
        "ec2", "describe-security-groups", "--filters", f"Name=group-name,Values={name}", region=region,
    )["SecurityGroups"]
    for group in groups:
        retry(lambda: aws("ec2", "delete-security-group", "--group-id", group["GroupId"], region=region))
    volumes = aws_json(
        "ec2", "describe-volumes", "--filters", f"Name=tag:BenchRun,Values={name}", region=region,
    )["Volumes"]
    for volume in volumes:
        if volume["State"] != "deleting":
            aws("ec2", "delete-volume", "--volume-id", volume["VolumeId"], region=region)
        aws("ec2", "wait", "volume-deleted", "--volume-ids", volume["VolumeId"], region=region, timeout=120)
    state["cleanup_verified"] = True
    state["cleanup_verified_at"] = datetime.now(timezone.utc).isoformat()
    print(f"{region}: EC2 resources removed", flush=True)


def clean_shared(name):
    commands = [
        ("iam", "remove-role-from-instance-profile", "--instance-profile-name", name, "--role-name", name),
        ("iam", "delete-instance-profile", "--instance-profile-name", name),
        ("iam", "delete-role-policy", "--role-name", name, "--policy-name", "benchmark-artifacts"),
        ("iam", "delete-role", "--role-name", name),
        ("s3", "rb", f"s3://{name}", "--force"),
    ]
    errors = []
    for args in commands:
        try:
            retry(lambda: aws(*args), attempts=3)
        except RuntimeError as error:
            if not any(code in str(error) for code in ("NoSuchEntity", "NoSuchBucket")):
                errors.append(str(error))
    return errors


def run(output, minutes, regions):
    account = aws_json("sts", "get-caller-identity")["Account"]
    name = f"pmnetbench-{account}-{uuid.uuid4().hex[:12]}"
    output.mkdir(parents=True, exist_ok=False)
    state = {region: {"label": REGIONS[region][0], "compute_usd_per_hour": REGIONS[region][1]}
             for region in regions}
    errors = {}
    results = []
    print(f"Run {name} saves results to {output}", flush=True)
    try:
        with tempfile.TemporaryDirectory(prefix="pmnetbench-") as work:
            setup(name, Path(work))
            start_epoch = math.ceil((time.time() + 180) / 60) * 60
            with ThreadPoolExecutor() as pool:
                futures = {region: pool.submit(launch, name, region, minutes, Path(work), row, start_epoch)
                           for region, row in state.items()}
                for region, future in futures.items():
                    try:
                        future.result()
                    except Exception as error:
                        errors[region] = str(error)
                        print(f"{region}: launch failed: {error}", flush=True)
            waiting = set(regions) - errors.keys()
            deadline = time.monotonic() + (minutes + 12) * 60
            while waiting and time.monotonic() < deadline:
                try:
                    objects = aws_json("s3api", "list-objects-v2", "--bucket", name, "--prefix", "results/")
                except RuntimeError as error:
                    print(f"Result polling will retry: {error}", flush=True)
                    time.sleep(20)
                    continue
                for key in (obj["Key"] for obj in objects.get("Contents", [])):
                    region = Path(key).name.removesuffix(".tar.gz")
                    if region not in waiting:
                        continue
                    try:
                        path = collect(name, region, output)
                        results.append(_load_result(path))
                        state[region]["result_directory"] = path.name
                        print(f"{region}: downloaded benchmark", flush=True)
                    except RuntimeError as error:
                        print(f"{region}: download will retry: {error}", flush=True)
                        continue
                    except (OSError, ValueError, tarfile.TarError) as error:
                        errors[region] = f"Result incomplete, see local bootstrap.log: {error}"
                        print(f"{region}: downloaded bootstrap diagnostics", flush=True)
                    waiting.remove(region)
                if waiting:
                    time.sleep(20)
            for region in waiting:
                errors[region] = "Timed out waiting for benchmark upload"
    except Exception as error:
        errors["controller"] = str(error)
    finally:
        with ThreadPoolExecutor() as pool:
            futures = {region: pool.submit(cleanup, name, region, row) for region, row in state.items()}
            for region, future in futures.items():
                try:
                    future.result()
                except Exception as error:
                    state[region]["cleanup_error"] = str(error)
        shared_errors = clean_shared(name)
        inventory = {"run_id": name, "instance_type": INSTANCE_TYPE, "requested_minutes": minutes,
                     "regions": state, "errors": errors, "shared_cleanup_errors": shared_errors}
        (output / "aws_run.json").write_text(json.dumps(inventory, indent=2) + "\n", encoding="utf-8")
    if results:
        _write_comparison(_rank_rows(results), output / "comparison")
    if errors or shared_errors or not all(row.get("cleanup_verified") for row in state.values()):
        raise SystemExit(f"Run or cleanup needs review. See {output / 'aws_run.json'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minutes", type=float, default=10)
    parser.add_argument("--output", type=Path, default=Path("aws_benchmark_results"))
    parser.add_argument("--regions", nargs="+", choices=REGIONS, default=list(EUROPE_REGIONS))
    args = parser.parse_args()
    if not 0 < args.minutes <= 30:
        parser.error("--minutes must be greater than zero and at most 30")
    signal.signal(signal.SIGTERM, lambda *_: signal.raise_signal(signal.SIGINT))
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run(args.output / stamp, args.minutes, list(dict.fromkeys(args.regions)))


if __name__ == "__main__":
    main()
