import subprocess

prompt = """
Run the /specify ceremony using requirements.md.
 
Generate spec.md, plan.md and tasks.md.
 
Persist all generated files to disk.
 
Commit the generated files.
"""

result = subprocess.run(
    [
        "copilot",
        "-p",
        prompt,
        "-s"
    ],
    capture_output=True,
    text=True
)

print(result.stdout)
print(result.stderr)