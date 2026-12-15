## Assistant

Use this command:

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis/
```

Explanation (brief, for sanity):
- `-a` → include hidden files/directories  
- `-L 5` → limit depth to 5 levels (adjust if needed)  

If `tree` is not installed on a system:
```bash
sudo pacman -S tree        # SteamOS / Arch
# or
sudo apt install tree     # Debian/Ubuntu
```

