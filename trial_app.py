import subprocess

result = subprocess.run(
    [
        "copilot",
        "-p",
        "/specify",
        "-s"
    ],
    capture_output=True,
    text=True
)

print(result.stdout)
print(result.stderr)