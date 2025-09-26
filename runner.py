"""Naive local runner for Python submissions.

WARNING: This is for local, trusted demos ONLY. Do NOT run untrusted code on machines with access to sensitive data or network.
"""
import argparse, subprocess, tempfile, os, sys, textwrap, shutil, time
from pathlib import Path

def run_python_file(file_path, input_data, timeout=2):
    # Writes input to a temp file and runs the python file, capturing stdout/stderr.
    # This uses subprocess without sandboxing. For production, use containers and strict limits.
    with tempfile.TemporaryDirectory() as tmpdir:
        src = Path(tmpdir) / 'submission.py'
        shutil.copy(file_path, src)
        proc = subprocess.Popen([sys.executable, str(src)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            out, err = proc.communicate(input=input_data, timeout=timeout)
        except subprocess.TimeoutExpired:
            proc.kill()
            return None, 'TLE', ''
        return out, err, proc.returncode

def compare_output(actual, expected):
    # Simple whitespace-stripped compare
    a = actual.strip()
    b = expected.strip()
    return a == b

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--submission-file', required=True)
    parser.add_argument('--input-file', required=True)
    parser.add_argument('--expected-file', required=False)
    args = parser.parse_args()

    input_data = open(args.input_file).read()
    expected = open(args.expected_file).read() if args.expected_file and os.path.exists(args.expected_file) else None

    out, err, rc = run_python_file(args.submission_file, input_data)
    if out is None:
        print('Result: TLE')
        return
    print('--- STDOUT ---')
    print(out)
    print('--- STDERR ---')
    print(err)
    if expected is not None:
        ok = compare_output(out, expected)
        print('--- MATCH? ---', ok)

if __name__ == '__main__':
    main()
