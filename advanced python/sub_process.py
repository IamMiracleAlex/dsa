import subprocess


# Example of using subprocess to run a shell command
result = subprocess.run(['ls', '-l'], capture_output=True, text=True)
print('Return Code:', result.returncode)
print('STDOUT:', result.stdout)
print('STDERR:', result.stderr)



# Example of using subprocess to run a Python script
script_code = """print('Hello from the subprocess!')"""
with open('temp_script.py', 'w') as script_file:
    script_file.write(script_code)

result = subprocess.run(['python3', 'temp_script.py'], capture_output=True, text=True)
print('Return Code:', result.returncode)
print('STDOUT:', result.stdout)


# Example of using subprocess to run a command and handle errors
try:
    result = subprocess.run(['ls', '/non_existent_directory'], capture_output=True, text=True, check=True)
except subprocess.CalledProcessError as e:
    print('An error occurred:')
    print('Return Code:', e.returncode)
    print('STDERR:', e.stderr)


# Simple pipe example
p1 = subprocess.run(['cat', 'textfile.txt'], capture_output=True, text=True)
p2 = subprocess.run(['grep', 'search_term'], input=p1.stdout, capture_output=True, text=True)
print('Filtered Output:', p2.stdout)

# Example of using subprocess to run a command with pipes
p1 = subprocess.Popen(['ps', 'aux'], stdout=subprocess.PIPE)
p2 = subprocess.Popen(['grep', 'python'], stdin=p1.stdout, stdout=subprocess.PIPE)
p1.stdout.close()  # Allow p1 to receive a SIGPIPE if p2 exits
output, _ = p2.communicate()
print('Filtered Output:', output.decode())

# Example of running direct shell commands (be cautious with shell=True, especially with untrusted input)
result = subprocess.run('echo $HOME', shell=True, capture_output=True, text=True)
print('Home Directory:', result.stdout.strip())