#!/usr/bin/env python3

import argparse
import subprocess
import os
import sys
import shutil
from pathlib import Path

class Blackhole:
    def __init__(self):
        pass
    
    def check_rsync_available(self):
        """Check if rsync is available locally"""
        if not shutil.which('rsync'):
            print("Error: rsync is not installed or not found in PATH")
            print("Please install rsync:")
            print("  - macOS: brew install rsync")
            print("  - Ubuntu/Debian: sudo apt install rsync")
            print("  - CentOS/RHEL: sudo yum install rsync")
            return False
        return True
    
    def check_remote_rsync(self, target_host):
        """Check if rsync is available on the remote machine"""
        try:
            cmd = ['ssh', target_host, 'which rsync']
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            if result.returncode != 0:
                print(f"Error: rsync is not installed on {target_host}")
                print("Please install rsync on the remote machine:")
                print("  - Ubuntu/Debian: sudo apt install rsync")
                print("  - macOS: brew install rsync")
                print("  - CentOS/RHEL: sudo yum install rsync")
                return False
            return True
        except subprocess.TimeoutExpired:
            print(f"Error: SSH connection to {target_host} timed out")
            return False
        except Exception as e:
            print(f"Error: Could not connect to {target_host}: {e}")
            return False
    
    def send_file(self, file_path, target_host, destination=None):
        """Send file directly to target machine using rsync"""
        if not os.path.exists(file_path):
            print(f"Error: File {file_path} does not exist")
            return False
        
        # Check if rsync is available locally and remotely
        if not self.check_rsync_available():
            return False
        
        if not self.check_remote_rsync(target_host):
            return False
        
        # Get absolute path and filename
        abs_file_path = os.path.abspath(file_path)
        filename = os.path.basename(file_path)
        
        # Set destination path on remote machine
        if destination is None:
            remote_path = f"{target_host}:~/{filename}"
        else:
            remote_path = f"{target_host}:{destination}"
        
        try:
            print(f"Sending {filename} to {target_host}...")
            
            # Use rsync to transfer the file
            cmd = [
                'rsync',
                '-avz',
                '--progress',
                abs_file_path,
                remote_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"Successfully sent {filename} to {target_host}")
                return True
            else:
                print(f"Transfer failed with exit code {result.returncode}")
                if result.stderr:
                    print(f"Error details: {result.stderr.strip()}")
                return False
                
        except KeyboardInterrupt:
            print(f"\nTransfer cancelled")
            return False
        except Exception as e:
            print(f"Error during transfer: {e}")
            return False
    
    def send_directory(self, dir_path, target_host, destination=None):
        """Send entire directory to target machine using rsync"""
        if not os.path.isdir(dir_path):
            print(f"Error: Directory {dir_path} does not exist")
            return False
        
        # Check if rsync is available locally and remotely
        if not self.check_rsync_available():
            return False
        
        if not self.check_remote_rsync(target_host):
            return False
        
        # Get absolute path and directory name
        abs_dir_path = os.path.abspath(dir_path)
        dirname = os.path.basename(dir_path)
        
        # Set destination path on remote machine
        if destination is None:
            remote_path = f"{target_host}:~/"
        else:
            remote_path = f"{target_host}:{destination}"
        
        try:
            print(f"Sending directory {dirname} to {target_host}...")
            
            # Use rsync to transfer the directory
            # Adding trailing slash to sync contents, not the directory itself
            cmd = [
                'rsync',
                '-avz',
                '--progress',
                f"{abs_dir_path}/",
                f"{remote_path}/{dirname}/"
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"Successfully sent directory {dirname} to {target_host}")
                return True
            else:
                print(f"Transfer failed with exit code {result.returncode}")
                if result.stderr:
                    print(f"Error details: {result.stderr.strip()}")
                return False
                
        except KeyboardInterrupt:
            print(f"\nTransfer cancelled")
            return False
        except Exception as e:
            print(f"Error during transfer: {e}")
            return False

def main():
    parser = argparse.ArgumentParser(description='Blackhole - One-way file transfer using rsync')
    parser.add_argument('file_or_dir', help='File or directory to send')
    parser.add_argument('target', help='Target machine (hostname or IP address)')
    parser.add_argument('--destination', '-d', help='Destination path on target machine (default: home directory)')
    parser.add_argument('--directory', action='store_true', help='Transfer entire directory')
    
    args = parser.parse_args()
    
    blackhole = Blackhole()
    
    if args.directory:
        success = blackhole.send_directory(args.file_or_dir, args.target, args.destination)
    else:
        success = blackhole.send_file(args.file_or_dir, args.target, args.destination)
    
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()