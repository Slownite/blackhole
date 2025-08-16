# Blackhole

A simple, one-way file transfer CLI tool that uses rsync to send files and directories to remote machines.

## Features

- **One-way transfer**: Send files from your machine to any remote machine
- **Simple syntax**: Just specify the file and target machine
- **Directory support**: Transfer entire directories with a single command
- **Reliable transfers**: Built on rsync for robust, resumable file transfers
- **Flexible destinations**: Send to home directory or specify custom paths
- **Easy installation**: Install globally with pipx

## Installation

### Using pipx (recommended)
```bash
pipx install git+https://github.com/Slownite/blackhole.git
```

### From source
```bash
git clone https://github.com/Slownite/blackhole.git
cd blackhole
pipx install .
```

## Prerequisites

- Python 3.6+
- `rsync` installed on both local and remote machines
- SSH access to the target machine

## Usage

### Basic file transfer
```bash
blackhole file.txt user@hostname
```

### Send to specific destination
```bash
blackhole file.txt user@192.168.1.100 -d /tmp/
```

### Transfer entire directory
```bash
blackhole my_folder user@hostname --directory
```

### Command options
```
positional arguments:
  file_or_dir           File or directory to send
  target                Target machine (hostname or IP address)

options:
  -h, --help            Show help message
  --destination, -d     Destination path on target machine (default: home directory)
  --directory           Transfer entire directory
```

## Examples

```bash
# Send a single file to user's home directory
blackhole document.pdf john@server.example.com

# Send a file to a specific directory
blackhole backup.tar.gz admin@192.168.1.50 -d /backups/

# Send an entire project directory
blackhole my_project/ developer@devserver --directory

# Send to a machine using IP address
blackhole data.csv user@10.0.0.5 -d /data/imports/
```

## How it works

Blackhole uses rsync over SSH to transfer files. The target format follows standard SSH conventions:

- `user@hostname`: Connect as 'user' to 'hostname'
- `user@ip_address`: Connect as 'user' to IP address
- Files are sent to the user's home directory by default
- Use `-d` to specify a different destination path

## Error handling

- Files that don't exist will show an error message
- Network connectivity issues will be reported by rsync
- Transfer progress is shown during the operation
- Ctrl+C cancels the transfer gracefully

## Security

- Uses SSH for secure authentication and encryption
- Requires existing SSH access to the target machine
- No additional authentication mechanisms needed
- Respects SSH key-based authentication and SSH config

## Troubleshooting

### "Permission denied" errors
- Ensure you have SSH access to the target machine
- Check if your SSH key is properly configured
- Verify the destination directory exists and is writable

### "rsync: command not found"
- Install rsync on both machines:
  - Ubuntu/Debian: `sudo apt install rsync`
  - macOS: `brew install rsync` or use built-in version
  - CentOS/RHEL: `sudo yum install rsync`

### Connection timeouts
- Check network connectivity to target machine
- Verify the hostname/IP address is correct
- Ensure SSH service is running on target machine

## Uninstallation

```bash
pipx uninstall blackhole
```

## Development

```bash
# Clone the repository
git clone https://github.com/yourusername/blackhole.git
cd blackhole

# Install in development mode
pipx install -e .

# Run tests
python -m pytest

# Build package
python -m build
```

## License

This project is released under the MIT License. See LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
