import paramiko
import os

def secure_file_transfer(host, username, password, local_file, remote_path):
    print(f"Connecting to {host}...")
    
    try:
        # Create SSH client
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        
        # Connect
        ssh.connect(hostname=host, username=username, password=password)
        print("Connection successful!")
        
        # Create SFTP session
        sftp = ssh.open_sftp()
        
        # Transfer file
        print(f"Transferring {local_file} to {remote_path}...")
        sftp.put(local_file, remote_path)
        print("File transferred successfully!")
        
        sftp.close()
        ssh.close()
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Example usage (these would be filled with real data)
    secure_file_transfer("192.168.1.1", "admin", "password", "local.txt", "/tmp/remote.txt")
