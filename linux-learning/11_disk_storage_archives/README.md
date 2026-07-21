# Phase 11: Disk, Storage & Archives

Managing storage is a critical skill in Linux. Whether your server is running out of space, or you need to bundle up files to send to someone else, this phase covers everything you need to know about disks and archives.

---

## 🎯 What You'll Learn

- Checking how much free space you have on your hard drives
- Finding out which folders are taking up the most space
- Understanding how Linux attaches drives (mounting)
- Bundling multiple files together into a single archive
- Compressing files to save space

---

## 📚 Key Concepts

### 1. Checking Disk Space (`df`, `du`)

To see the big picture (whole drives), use `df` (Disk Free).
To see the small picture (specific folders), use `du` (Disk Usage).

> 💡 **Analogy:** `df` tells you the total size of your house and how much is empty. `du` tells you exactly how much space the furniture in a specific room is taking up.

```bash
# Show disk space on all mounted filesystems
df

# Show it in "Human Readable" format (Megabytes, Gigabytes)
df -h

# Show the size of a specific directory and its contents
du -h /var/log/

# Show ONLY the total summary of a directory (-s for summary)
du -sh /home/rahul/
```

### 2. Disks and Mounting (`lsblk`, `mount`)

Unlike Windows, where new drives get a letter (like `D:` or `E:`), Linux attaches drives to empty folders in the existing filesystem. This is called **mounting**.

```bash
# List all block devices (hard drives, USBs, partitions)
lsblk

# Mount a USB drive (typically requires sudo)
# format: mount [device_file] [mount_point]
sudo mount /dev/sdb1 /mnt/usb

# Unmount the drive safely before removing it
sudo umount /mnt/usb
```
*Note: The `/etc/fstab` file is where Linux looks during boot to see which drives it should mount automatically.*

### 3. Bundling Files (`tar`)

The `tar` (Tape Archive) command takes multiple files and folders and squishes them together into a single file (called a tarball). **It does NOT compress them by default!**

> 💡 **Analogy:** `tar` is like taking a bunch of loose clothes and packing them neatly into a single suitcase. It makes them easier to carry, but the suitcase still weighs the same as the clothes inside.

```bash
# CREATE an archive (-c: create, -v: verbose, -f: filename)
tar -cvf backup.tar /home/rahul/documents/

# VIEW what is inside an archive (-t: list)
tar -tvf backup.tar

# EXTRACT an archive (-x: extract)
tar -xvf backup.tar
```

### 4. Compressing Files (`gzip`, `zip`)

To actually make files smaller, we use compression tools.

> 💡 **Analogy:** If `tar` is putting clothes in a suitcase, `gzip` is using a vacuum-seal bag to suck all the air out so the suitcase is half the size.

```bash
# Compress a file (replaces file.txt with file.txt.gz)
gzip file.txt

# Decompress a file
gunzip file.txt.gz

# The ZIP format (popular on Windows)
zip -r backup.zip folder_to_zip/
unzip backup.zip
```

### 5. Tar + Compression (The Linux Way)

In Linux, we usually bundle and compress at the exact same time using `tar` flags.

```bash
# Create a gzip compressed tarball (-z flag)
tar -czvf project.tar.gz project_folder/

# Extract a gzip compressed tarball
tar -xzvf project.tar.gz

# Create a bzip2 compressed tarball (smaller, but slower) (-j flag)
tar -cjvf project.tar.bz2 project_folder/
```

### 6. The Destroyer of Disks (`dd`)

The `dd` command (often jokingly called "disk destroyer") is used to copy raw data block-by-block. It is extremely powerful and extremely dangerous. It is often used to create bootable USB drives or backup entire partitions.

```bash
# VERY DANGEROUS! Copies an entire drive (sda) to another drive (sdb)
# sudo dd if=/dev/sda of=/dev/sdb bs=4M
```

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **Mounting** | The process of attaching a storage device to a directory so it can be accessed. |
| **Tarball** | A slang term for an archive file created by the `tar` command (usually `.tar.gz`). |
| **Block Device** | A hardware device that reads/writes data in blocks (like a hard drive or USB). |

---

## 💡 Practice Tips

1. **Remember the `tar` flags:** 
   - `c` = create
   - `x` = extract
   - `t` = test/list
   - `v` = verbose (show me what's happening)
   - `f` = file (MUST be the last flag before the filename!)
   - `z` = gzip compression
2. **Use `-h` everywhere:** `df`, `du`, and `ls` all support the `-h` (human-readable) flag. Always use it unless a script specifically needs raw byte counts.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Check your system's free disk space
- ✅ Find which folders are taking up the most room
- ✅ Understand how drives are mounted in Linux
- ✅ Create, view, and extract `.tar` archives
- ✅ Compress and decompress files using `gzip` and `zip`

Move on to **Phase 12: Networking Basics** when you're comfortable with these concepts!
