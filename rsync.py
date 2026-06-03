# simple rsync wrapper for python
import subprocess
import argparse

def rsync(source, dest, options=None, ssh_key=None):
    cmd = ["rsync", "-avz", "--progress"]
    if options:
        cmd.extend(options)
    if ssh_key:
        cmd.extend(["-e", f"ssh -i {ssh_key}"])
    cmd.extend([source, dest])
    return subprocess.run(cmd, check=True, capture_output=True, text=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="rsync wrapper")
    parser.add_argument("source")
    parser.add_argument("dest")
    parser.add_argument("--ssh-key", default=None)
    parser.add_argument("--options", nargs="*", default=None, help="extra rsync flags")
    args = parser.parse_args()

    try:
        result = rsync(args.source, args.dest, options=args.options, ssh_key=args.ssh_key)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"rsync failed (exit {e.returncode}):")
        print(e.stderr)
        raise SystemExit(e.returncode)

