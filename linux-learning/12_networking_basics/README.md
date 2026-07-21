# Phase 12: Networking Basics

Linux is the backbone of the internet. Most servers running websites, databases, and APIs are Linux machines. In this phase, we'll learn how to explore the network, test connections, download files, and securely connect to other computers.

---

## 🎯 What You'll Learn

- Finding your computer's IP address
- Testing if another computer is online
- Downloading files directly from the command line
- Resolving website names to IP addresses
- Securely connecting to remote servers (SSH)
- Copying files securely between computers

---

## 📚 Key Concepts

### 1. IP Addresses and DNS

Every computer on a network needs an address so others can find it.

> 💡 **Analogy:** 
> - **IP Address:** Like the GPS coordinates or physical street address of your house (e.g., `192.168.1.5`).
> - **DNS (Domain Name System):** Like your phone's contact list. You don't memorize your friend's phone number; you just look up "Priya". DNS translates `google.com` into `142.250.190.46`.

```bash
# Check your IP address (modern way)
ip addr

# Check your IP address (older way, still common)
ifconfig

# Translate a website name to an IP address (DNS lookup)
nslookup google.com
dig google.com
```

### 2. Testing Connections (`ping`)

The easiest way to check if a server is online is to "ping" it. It sends a tiny packet of data and waits for a reply.

```bash
# Ping Google's server (press Ctrl+C to stop!)
ping google.com

# Ping exactly 4 times and stop automatically
ping -c 4 google.com
```

### 3. Downloading Files (`wget`, `curl`)

Why open a browser to download a file when the terminal is faster?

```bash
# Download a file and save it with its original name
wget https://example.com/file.zip

# Download a file and save it with a NEW name (-O for Output)
wget -O my_download.zip https://example.com/file.zip

# curl is similar, but by default it prints to the screen. 
# Use -o (lowercase) to save to a file:
curl -o my_download.zip https://example.com/file.zip

# Fetch just the HTTP headers (useful for debugging websites)
curl -I https://google.com
```

### 4. Remote Access (`ssh`)

SSH (Secure Shell) is how you log into a remote Linux server securely. All data sent between you and the server is encrypted.

> 💡 **Analogy:** SSH is like an armored, bulletproof tunnel between your house and an office building. Nobody outside the tunnel can see what you are sending back and forth.

```bash
# Log into a server (replace user and IP)
# Format: ssh username@ip_address
ssh rahul@192.168.1.100

# Once connected, your terminal is now controlling the REMOTE machine!
# Type 'exit' to close the connection and return to your machine.
```

*(Note: Usually you authenticate with a password, but system administrators prefer **SSH Keys**, which are like digital cryptographic badges that log you in automatically and securely.)*

### 5. Copying Files Over the Network (`scp`, `rsync`)

If you want to send a file to a remote server, you don't use email or Google Drive. You use `scp` (Secure Copy) or `rsync`.

```bash
# Copy a file FROM your computer TO a remote server
scp report.pdf rahul@192.168.1.100:/home/rahul/documents/

# Copy a file FROM a remote server TO your current folder (.)
scp rahul@192.168.1.100:/var/log/syslog .

# Rsync is a smarter, faster alternative for large backups.
# It only copies the parts of files that changed! (-a = archive, v = verbose, z = compress)
rsync -avz my_project/ rahul@192.168.1.100:/home/rahul/backup/
```

### 6. Checking Open Ports (`ss`, `netstat`)

If you are running a web server, you want to make sure it is actually listening for connections on the correct port (like Port 80 for HTTP).

```bash
# Show listening ports (modern)
ss -tuln

# Show listening ports (legacy, requires net-tools)
netstat -tuln
```

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **Localhost** | A special hostname that always points to *your own* computer (`127.0.0.1`). |
| **Port** | A numbered "door" on an IP address. Web traffic goes to port 80 or 443, SSH goes to port 22. |
| **Ping** | A utility used to test the reachability of a host on an IP network. |
| **DNS** | Domain Name System — the phonebook of the internet. |

---

## 💡 Practice Tips

1. **Beware the endless ping:** On Windows, `ping` stops after 4 tries. On Linux, it runs forever until you press `Ctrl+C`. Get used to adding `-c 4`!
2. **Ping `localhost`:** If you want to test if your computer's own networking stack is working, run `ping 127.0.0.1`.
3. **Use `/etc/hosts` for shortcuts:** You can manually edit the `/etc/hosts` file to create your own DNS rules (e.g., make `myserver` point to `192.168.1.50`).

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Check your IP address
- ✅ Test network connectivity with `ping`
- ✅ Download files from the web using `wget` and `curl`
- ✅ Understand how to connect to remote servers via SSH
- ✅ Securely transfer files across a network

Move on to **Phase 13: Package Management & Software** when you're comfortable with these concepts!
