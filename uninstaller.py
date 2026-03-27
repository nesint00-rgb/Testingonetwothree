#!/usr/bin/env python3
"""Mass app uninstaller for Android via Termux."""

import subprocess
import sys

def get_user_apps():
    """Get list of user-installed apps."""
    result = subprocess.run(
        "cmd package list packages -3 2>/dev/null || pm list packages -3 2>/dev/null",
        shell=True, capture_output=True, text=True
    )
    apps = sorted([
        line.replace("package:", "").strip()
        for line in result.stdout.strip().split("\n")
        if line.strip()
    ])
    return apps

def uninstall_app(package):
    """Try to uninstall an app."""
    # Try normal uninstall first, then user-level removal
    result = subprocess.run(
        f"pm uninstall {package} 2>/dev/null",
        shell=True, capture_output=True, text=True
    )
    if "Success" in result.stdout:
        return True, "Uninstalled"

    # Fallback: remove for current user only
    result = subprocess.run(
        f"pm uninstall -k --user 0 {package} 2>/dev/null",
        shell=True, capture_output=True, text=True
    )
    if "Success" in result.stdout:
        return True, "Removed for current user"

    return False, result.stdout.strip() or result.stderr.strip() or "Failed"

def main():
    print("=" * 50)
    print("  MASS APP UNINSTALLER")
    print("=" * 50)
    print()

    apps = get_user_apps()
    if not apps:
        print("No user-installed apps found (or permission denied).")
        return

    print(f"Found {len(apps)} user-installed apps.\n")

    # Display numbered list
    for i, app in enumerate(apps, 1):
        print(f"  {i:3d}. {app}")

    print()
    print("-" * 50)
    print("INSTRUCTIONS:")
    print("  - Enter numbers separated by spaces: 1 5 12 34")
    print("  - Enter a range: 10-20")
    print("  - Enter 'all' to select everything (careful!)")
    print("  - Enter 'search KEYWORD' to filter the list")
    print("  - Enter 'q' to quit")
    print("-" * 50)

    while True:
        print()
        choice = input("Select apps to uninstall: ").strip()

        if choice.lower() == 'q':
            print("Bye!")
            return

        if choice.lower().startswith('search '):
            keyword = choice[7:].lower()
            matches = [(i, app) for i, app in enumerate(apps, 1) if keyword in app.lower()]
            if matches:
                print(f"\nApps matching '{keyword}':")
                for i, app in matches:
                    print(f"  {i:3d}. {app}")
            else:
                print(f"No apps matching '{keyword}'")
            continue

        # Parse selection
        selected = set()
        if choice.lower() == 'all':
            selected = set(range(1, len(apps) + 1))
        else:
            for part in choice.split():
                if '-' in part:
                    try:
                        start, end = part.split('-')
                        selected.update(range(int(start), int(end) + 1))
                    except ValueError:
                        print(f"Invalid range: {part}")
                        continue
                else:
                    try:
                        selected.add(int(part))
                    except ValueError:
                        print(f"Invalid number: {part}")
                        continue

        # Filter valid selections
        selected = sorted([s for s in selected if 1 <= s <= len(apps)])

        if not selected:
            print("No valid apps selected.")
            continue

        # Confirm
        print(f"\nYou selected {len(selected)} app(s) to uninstall:")
        for s in selected:
            print(f"  - {apps[s-1]}")

        confirm = input(f"\nProceed with uninstalling {len(selected)} app(s)? (yes/no): ").strip().lower()
        if confirm != 'yes':
            print("Cancelled.")
            continue

        # Uninstall
        print()
        success_count = 0
        fail_count = 0
        for s in selected:
            package = apps[s-1]
            print(f"  Removing {package}... ", end="", flush=True)
            ok, msg = uninstall_app(package)
            if ok:
                print(f"OK ({msg})")
                success_count += 1
            else:
                print(f"FAILED ({msg})")
                fail_count += 1

        print(f"\nDone! {success_count} removed, {fail_count} failed.")
        print("Note: Some apps may need a reboot to fully disappear.")

        # Refresh list
        apps = get_user_apps()
        if apps:
            print(f"\n{len(apps)} apps remaining.")

if __name__ == "__main__":
    main()
