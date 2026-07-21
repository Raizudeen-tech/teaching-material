#!/bin/bash
# =============================================================================
# Phase 16: Real-World Projects & Automation — Solutions
# =============================================================================
# These are complete solutions for Projects 1-5.
# =============================================================================

# Note: Project 1 is already fully solved in examples.sh!

# =============================================================================
# Project 2: Automated Backup Script
# =============================================================================
backup_project() {
    local SOURCE_DIR="source_data"
    
    # Check if source directory exists
    if [ ! -d "$SOURCE_DIR" ]; then
        echo "Error: Directory '$SOURCE_DIR' does not exist."
        return 1
    fi

    # Generate filename with today's date
    local DATE=$(date +%F) # Format: YYYY-MM-DD
    local BACKUP_FILE="backup_${DATE}.tar.gz"

    echo "Backing up '$SOURCE_DIR' to '$BACKUP_FILE'..."
    
    # Create the compressed archive
    tar -czf "$BACKUP_FILE" "$SOURCE_DIR"

    # Verify success
    if [ $? -eq 0 ]; then
        echo "✅ Backup successful!"
        # Show the size of the new backup file
        du -h "$BACKUP_FILE"
    else
        echo "❌ Backup failed."
    fi
}


# =============================================================================
# Project 3: Log Analyzer
# =============================================================================
analyze_logs() {
    local LOG_FILE="auth.log"
    
    echo "--- Failed Login Report ---"
    
    # 1. Count total failed attempts
    local TOTAL_FAILS=$(grep "Failed" "$LOG_FILE" | wc -l)
    echo "Total Failed Attempts: $TOTAL_FAILS"
    
    echo ""
    echo "--- Failed Attempts by IP Address ---"
    
    # 2. Extract IPs, sort, and count
    # Logic: 
    # grep "Failed": Get only failed lines
    # awk '{print $11}': The IP address is usually the 11th word in an auth.log line
    # sort | uniq -c: Sort them and count duplicates
    # sort -nr: Sort by the count (number) in reverse order (highest first)
    
    grep "Failed" "$LOG_FILE" | awk '{print $11}' | sort | uniq -c | sort -nr
}


# =============================================================================
# Project 4: User Management Menu
# =============================================================================
user_menu() {
    while true; do
        echo ""
        echo "--- USER MANAGEMENT MENU ---"
        echo "1. Add User"
        echo "2. Delete User"
        echo "3. List System Users"
        echo "4. Exit"
        read -p "Choose an option (1-4): " OPTION

        case $OPTION in
            1)
                read -p "Enter username to add: " NEW_USER
                echo "Simulating: sudo useradd -m $NEW_USER"
                echo "User $NEW_USER added successfully (simulated)."
                ;;
            2)
                read -p "Enter username to delete: " DEL_USER
                echo "Simulating: sudo userdel -r $DEL_USER"
                echo "User $DEL_USER deleted successfully (simulated)."
                ;;
            3)
                echo "System Users:"
                # Extract the 1st field from /etc/passwd separated by ':'
                cut -d ':' -f 1 /etc/passwd | head -n 10
                echo "... (truncated for space)"
                ;;
            4)
                echo "Exiting menu..."
                break
                ;;
            *)
                echo "Invalid option. Please enter 1, 2, 3, or 4."
                ;;
        esac
    done
}


# =============================================================================
# Project 5: Server Health Checker
# =============================================================================
check_servers() {
    local SERVERS=("google.com" "localhost" "this-website-is-fake-12345.com")
    local LOG_FILE="offline.log"
    
    # Clear previous log
    > "$LOG_FILE"
    
    echo "Checking server status..."
    
    for SERVER in "${SERVERS[@]}"; do
        # Ping exactly once (-c 1), hide output (-q), timeout after 2 seconds (-W 2)
        if ping -c 1 -q -W 2 "$SERVER" > /dev/null 2>&1; then
            echo "✅ [ONLINE]  $SERVER"
        else
            echo "❌ [OFFLINE] $SERVER"
            echo "$(date): $SERVER is offline" >> "$LOG_FILE"
        fi
    done
    
    echo "Offline servers logged to $LOG_FILE"
}
