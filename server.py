import os
import logging
from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer

def main():
    # Setup logging
    logging.basicConfig(level=logging.INFO)

    # Get environment variables
    ftp_user = os.getenv("FTP_USER", "user")
    ftp_password = os.getenv("FTP_PASSWORD", "password")
    ftp_port = int(os.getenv("FTP_PORT", 21))
    masquerade_address = os.getenv("MASQUERADE_ADDRESS", None)
    passive_ports_min = int(os.getenv("PASSIVE_PORTS_MIN", 30000))
    passive_ports_max = int(os.getenv("PASSIVE_PORTS_MAX", 30009))

    # Define the directory to share
    ftp_directory = "/data"
    if not os.path.exists(ftp_directory):
        os.makedirs(ftp_directory)

    # Instantiate a dummy authorizer for managing 'virtual' users
    authorizer = DummyAuthorizer()

    # Define a new user having full r/w permissions
    authorizer.add_user(ftp_user, ftp_password, ftp_directory, perm="elradfmwMT")

    # Instantiate FTP handler class
    handler = FTPHandler
    handler.authorizer = authorizer

    # Configure passive ports
    handler.passive_ports = range(passive_ports_min, passive_ports_max + 1)
    
    if masquerade_address:
        handler.masquerade_address = masquerade_address

    # Instantiate FTP server class
    server = FTPServer(("0.0.0.0", ftp_port), handler)

    # Set a limit for connections
    server.max_cons = 256
    server.max_cons_per_ip = 5

    # Start ftp server
    logging.info(f"Starting FTP server on port {ftp_port}")
    logging.info(f"User: {ftp_user}")
    logging.info(f"Passive ports: {passive_ports_min}-{passive_ports_max}")
    server.serve_forever()

if __name__ == "__main__":
    main()
