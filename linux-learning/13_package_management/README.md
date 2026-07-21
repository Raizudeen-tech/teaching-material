# Phase 13: Package Management & Software

Welcome to Phase 13! 🎉 Now that you can navigate, script, and manage your Linux system,
it's time to learn how to **install, remove, and manage software**. This is one of the most
practical skills you'll use every day — whether you're setting up a development environment
in Bengaluru or configuring a server in Chennai, package management is at the heart of it all.

---

## 🎯 What You'll Learn

- Understand what packages, dependencies, and repositories are
- Use **APT** (Advanced Package Tool) to install, update, and remove software
- Work with **dpkg** to manage `.deb` files directly
- Add third-party repositories using **PPAs**
- Install software using **Snap** and understand **Flatpak**
- Get a brief overview of compiling software from source
- Use **apt-cache** to search and explore package information

---

## 📚 Key Concepts

### 1. What Are Packages and Package Managers?

A **package** is a bundled archive containing a piece of software, its configuration files,
and metadata about what other software it needs to work properly.

A **package manager** is the tool that handles downloading, installing, updating, and
removing these packages for you.

> 💡 **Analogy:** Think of a package manager as an **app store for Linux**. Just like you
> search for an app on Google Play Store, tap "Install," and it handles everything — a
> package manager does the same thing from the terminal. You say `apt install firefox`
> and it downloads, installs, and configures Firefox for you!

### 2. Dependencies — The Chain of Requirements

**Dependencies** are other packages that a piece of software needs to function. When you
install a package, the package manager automatically installs its dependencies too.

> 💡 **Analogy:** Dependencies are like **ingredients needed for a recipe**. If you want
> to make biryani, you need rice, spices, meat/vegetables, and oil. You can't make it
> without the ingredients. Similarly, a text editor might need a graphics library, a
> spell-check library, and a font renderer — all of which are dependencies.

### 3. Repositories — Where Packages Live

A **repository** (repo) is a remote server that stores packages. Ubuntu/Debian systems
come pre-configured with official repositories.

| Repository Type | Description | Example |
|----------------|-------------|---------|
| **Main** | Officially supported, open-source software | `firefox`, `vim`, `git` |
| **Universe** | Community-maintained open-source software | `vlc`, `htop` |
| **Restricted** | Proprietary drivers (e.g., NVIDIA) | `nvidia-driver` |
| **Multiverse** | Software with legal/copyright restrictions | `libdvd-pkg` |

### 4. APT — Advanced Package Tool

APT is the **primary package manager** for Debian-based systems (Ubuntu, Linux Mint, Pop!_OS).
Here are the essential commands:

#### Updating Package Lists
```bash
# Always run this FIRST before installing anything
# It downloads the latest list of available packages from repositories
sudo apt update
```

#### Upgrading Installed Packages
```bash
# Upgrade all installed packages to their latest versions
sudo apt upgrade

# Upgrade with smarter dependency handling (can install/remove packages if needed)
sudo apt full-upgrade
```

#### Installing Packages
```bash
# Install a single package
sudo apt install vim

# Install multiple packages at once
sudo apt install git curl wget

# Install without asking for confirmation
sudo apt install -y nodejs
```

#### Removing Packages
```bash
# Remove a package (keeps configuration files)
sudo apt remove firefox

# Remove a package AND its configuration files
sudo apt purge firefox

# Remove packages that were installed as dependencies but are no longer needed
sudo apt autoremove
```

#### Searching and Exploring
```bash
# Search for packages by name or description
apt search "text editor"

# Show detailed information about a package
apt show vim

# List installed packages
apt list --installed

# List packages that can be upgraded
apt list --upgradable
```

> ⚠️ **Important:** `apt update` does NOT install or upgrade anything — it only refreshes
> the list of available packages. Think of it as "checking the menu" before ordering!

### 5. apt-cache — Querying the Package Cache

`apt-cache` provides more detailed package queries:

```bash
# Search for packages
apt-cache search nginx

# Show package details
apt-cache show nginx

# Show package dependencies
apt-cache depends nginx

# Show what depends on a package (reverse dependencies)
apt-cache rdepends nginx

# Show package statistics
apt-cache stats
```

### 6. dpkg — The Low-Level Package Manager

While APT handles repositories and dependencies, **dpkg** works directly with `.deb` files.
It's the engine under APT's hood.

```bash
# Install a .deb file
sudo dpkg -i package-name.deb

# Remove a package
sudo dpkg -r package-name

# Remove package and config files
sudo dpkg -P package-name

# List all installed packages
dpkg -l

# List files installed by a package
dpkg -L vim

# Find which package owns a file
dpkg -S /usr/bin/vim

# Show package information
dpkg --info package-name.deb
```

> 💡 **Analogy:** If APT is like ordering food through Swiggy (it handles everything —
> finding the restaurant, placing the order, delivery), then dpkg is like cooking yourself
> from a recipe card (`.deb` file). You have more control, but you handle the details.

| Feature | APT | dpkg |
|---------|-----|------|
| Handles dependencies | ✅ Yes, automatically | ❌ No |
| Downloads from repos | ✅ Yes | ❌ No (needs local file) |
| Works with `.deb` files | Internally uses dpkg | ✅ Yes, directly |
| Best for | Daily package management | Manual `.deb` installs |

### 7. Adding PPAs (Personal Package Archives)

**PPAs** are third-party repositories hosted on Launchpad. They let you install software
that's not in the official Ubuntu repositories or get newer versions.

```bash
# Add a PPA
sudo add-apt-repository ppa:user/ppa-name

# After adding, always update the package list
sudo apt update

# Then install the package
sudo apt install package-name

# Remove a PPA
sudo add-apt-repository --remove ppa:user/ppa-name
```

> ⚠️ **Warning:** Only add PPAs from sources you trust! Untrusted PPAs can contain
> malicious or unstable software. Always verify the PPA maintainer's reputation.

### 8. Snap Packages

**Snap** is a universal package format by Canonical. Snap packages are self-contained —
they bundle all dependencies inside, so they work on any Linux distro.

```bash
# Install a snap package
sudo snap install vlc

# Install with classic confinement (less restricted)
sudo snap install code --classic

# List installed snaps
snap list

# Find a snap
snap find "image editor"

# Update all snaps
sudo snap refresh

# Remove a snap
sudo snap remove vlc

# Show snap info
snap info vlc
```

| Feature | APT (.deb) | Snap |
|---------|-----------|------|
| Speed | ✅ Faster startup | ❌ Slower startup |
| Size | ✅ Smaller (shared deps) | ❌ Larger (bundled deps) |
| Updates | Manual (`apt upgrade`) | ✅ Auto-updates |
| Sandboxing | ❌ No isolation | ✅ Sandboxed |
| Availability | Debian/Ubuntu only | ✅ Cross-distro |

### 9. Flatpak — Another Universal Format

**Flatpak** is similar to Snap but community-driven. It's popular on Fedora, Linux Mint,
and other distros.

```bash
# Install Flatpak support (if not already installed)
sudo apt install flatpak

# Add Flathub repository (the main Flatpak repo)
flatpak remote-add --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo

# Install an application
flatpak install flathub org.gimp.GIMP

# Run a Flatpak app
flatpak run org.gimp.GIMP

# List installed Flatpak apps
flatpak list

# Remove a Flatpak app
flatpak uninstall org.gimp.GIMP
```

### 10. Compiling from Source (Brief Overview)

Sometimes software isn't available as a package. In those cases, you can compile it from
source code. This is the traditional way of installing software on Unix/Linux.

```bash
# Step 1: Download the source code
wget https://example.com/software-1.0.tar.gz

# Step 2: Extract the archive
tar -xzf software-1.0.tar.gz
cd software-1.0/

# Step 3: Configure (checks for required libraries/tools)
./configure

# Step 4: Compile the source code
make

# Step 5: Install the compiled software
sudo make install
```

> 💡 **Analogy:** If installing a `.deb` is like buying ready-made furniture from IKEA,
> compiling from source is like building furniture from raw wood. You have full control,
> but it takes more effort and skill.

| Step | What It Does |
|------|-------------|
| `./configure` | Checks your system for required tools and libraries |
| `make` | Compiles the source code into executable binaries |
| `sudo make install` | Copies the compiled files to system directories |

---

## 🧠 Key Terminology

| Term | Definition |
|------|-----------|
| **Package** | A bundled archive of software, config files, and metadata |
| **Dependency** | Software that another package requires to function |
| **Repository** | A remote server storing packages for download |
| **APT** | Advanced Package Tool — high-level package manager for Debian/Ubuntu |
| **dpkg** | Low-level Debian package manager that works with `.deb` files |
| **PPA** | Personal Package Archive — third-party Ubuntu repository |
| **Snap** | Universal, sandboxed package format by Canonical |
| **Flatpak** | Universal, sandboxed package format (community-driven) |
| **apt-cache** | Tool for querying the local package cache |
| **Source compilation** | Building software from its source code |

---

## 💡 Practice Tips

1. **Always `apt update` first** — Before installing anything, refresh your package list.
2. **Use `apt search` before installing** — Make sure you're installing the right package.
3. **Prefer APT over dpkg** — APT handles dependencies automatically; use dpkg only for local `.deb` files.
4. **Clean up regularly** — Run `sudo apt autoremove` to remove unused dependencies.
5. **Be cautious with PPAs** — Only add trusted PPAs and remove them if you no longer need them.
6. **Read `apt show` output** — It tells you the package size, description, and dependencies.
7. **Try Snap for newer versions** — If APT has an older version, check if Snap has a newer one.
8. **Don't mix package formats unnecessarily** — Stick to APT for most things; use Snap/Flatpak when needed.

---

## 📝 What's Next?

After completing this phase, you should be able to:
- ✅ Install and remove software using APT
- ✅ Query package information with `apt-cache` and `apt show`
- ✅ Install `.deb` files using dpkg
- ✅ Add and remove PPAs
- ✅ Install and manage Snap packages
- ✅ Understand when to compile from source

Move on to **Phase 14: System Administration Essentials** when you're comfortable with these concepts!
