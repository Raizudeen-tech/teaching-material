# Phase 3: Working with Files & Directories

Welcome back! Now that you know how to navigate the filesystem, it's time to learn how to manipulate it. In this phase, we'll learn how to create, copy, move, and delete files and directories.

---

## 🎯 What You'll Learn

- Creating empty files and new directories
- Copying and moving files around the filesystem
- Renaming files (hint: it's the same as moving them!)
- Deleting files and directories safely
- Using wildcards to work with multiple files at once
- Creating shortcuts using links
- Inspecting file details

---

## 📚 Key Concepts

### 1. Creating Files and Directories (`touch`, `mkdir`)

To create an empty file, we use the `touch` command. To create a new directory (folder), we use `mkdir` (Make Directory).

> 💡 **Analogy:** Think of `touch` as grabbing a blank piece of paper, and `mkdir` as creating a new empty physical folder to put papers into.

```bash
# Create an empty file
touch notes.txt

# Create multiple files at once
touch file1.txt file2.txt file3.txt

# Create a new directory
mkdir my_project

# Create nested directories (creates 'parent' and 'child' at the same time)
mkdir -p parent/child/grandchild
```

### 2. Copying and Moving (`cp`, `mv`)

The `cp` (Copy) command makes a duplicate of a file or directory.
The `mv` (Move) command moves a file or directory from one place to another. **It is also used to rename files.**

> 💡 **Analogy:** `cp` is like using a photocopier — you keep the original and get a duplicate. `mv` is like physically picking up a folder and putting it in a different drawer.

```bash
# Copy a file
cp notes.txt backup_notes.txt

# Copy a directory (requires -r for 'recursive')
cp -r my_project backup_project

# Move a file to a directory
mv notes.txt my_project/

# Rename a file
mv old_name.txt new_name.txt
```

### 3. Deleting Files and Directories (`rm`, `rmdir`)

The `rm` (Remove) command deletes files. The `rmdir` command deletes *empty* directories.

> ⚠️ **Warning:** Unlike Windows or macOS, Linux terminal deletion does **NOT** go to a Recycle Bin. Once you delete it, it's gone forever!

```bash
# Delete a file
rm old_notes.txt

# Prompt for confirmation before deleting
rm -i important.txt

# Delete a directory and everything inside it
rm -r my_project

# FORCE delete everything inside without asking (BE VERY CAREFUL)
rm -rf folder_to_destroy
```

### 4. Wildcards (The Magic Stars)

Wildcards let you select multiple files based on patterns instead of typing each name individually.

- `*` : Matches any number of characters
- `?` : Matches exactly one single character
- `[...]` : Matches any one of the characters in the brackets

```bash
# List all files ending in .txt
ls *.txt

# Delete all files starting with 'temp'
rm temp*

# Move file1.txt, file2.txt, file3.txt (but not file10.txt)
mv file?.txt backup/

# List files ending in either .jpg or .png
ls *.[jp][pn]g
```

### 5. Shortcuts / Links (`ln`)

Links are pointers to files. A **soft link** (symlink) is like a desktop shortcut. If the original file is deleted, the shortcut breaks. A **hard link** is like a second name for the exact same file content on the hard drive.

> 💡 **Analogy:** A soft link is a bookmark to a website. A hard link is giving someone a duplicate set of keys to your house.

```bash
# Create a soft link (shortcut) - Most common!
ln -s /path/to/original.txt shortcut.txt

# Create a hard link
ln original.txt hardlink.txt
```

### 6. Inspecting Files (`stat`, `file`)

Sometimes you need to know more about a file than just its name.

```bash
# See detailed file statistics (size, permissions, timestamps)
stat document.txt

# Determine what type of data is in a file (text, image, script, etc.)
file unknown_file
```

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **Recursive (`-r`)** | Performing an action on a directory and all its contents (folders inside folders). |
| **Wildcard** | A special character (like `*`) used to match multiple filenames at once. |
| **Symlink** | A symbolic link (soft link) that acts as a shortcut to another file or directory. |
| **Interactive (`-i`)** | A flag that makes a command ask for your confirmation before proceeding. |

---

## 💡 Practice Tips

1. **Always use `-i` with `rm`:** When learning, get in the habit of using `rm -i` so you don't accidentally delete something important.
2. **Double-check your wildcards:** Before running `rm *`, run `ls *` to see exactly what files will be affected.
3. **Remember `-r` for directories:** You cannot `cp` or `rm` a directory without the `-r` flag if it has files inside it.
4. **Renaming is moving:** There is no `rename` command by default. To rename, you just `mv` the file to its new name.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Create files and directories
- ✅ Copy, move, and rename files
- ✅ Safely delete files and directories
- ✅ Use wildcards to manage multiple files
- ✅ Create symbolic links

Move on to **Phase 4: Viewing & Editing Files** when you're comfortable with these concepts!
