# This script updates the server configuration file by changing the value of a specified key
def update_server_config(config_file, key, value):
    with open(config_file, 'r') as file:
        lines =file.readlines()
    # Open the file in write mode to overwrite it with updated content
    with open(config_file, 'w') as file:
        for line in lines:
            # Check if the line starts with the specified key followed by an equals sign
            if line.startswith(key+'='):
                file.write(f"{key}={value}\n")
            # If the line does not match the key, write it back unchanged
            else:
                file.write(line)
# Example usage
config_file="server.conf"
key="MAX_CONNECTIONS"
value="800" 

update_server_config(config_file, key, value)