<p align="center">
  <img width="650px" height="100px" src="Icon/Banner.png">
</p>

<p align = "center">
  <img src = "https://img.shields.io/github/stars/Lucksi/Mr.Holmes">
  <img src = "https://img.shields.io/github/forks/Lucksi/Mr.Holmes">
  <img src = "https://img.shields.io/badge/Maintained%3F-yes-green.svg">
  <img src = "https://img.shields.io/github/license/Lucksi/Mr.Holmes">
  <img src = "https://img.shields.io/github/repo-size/Lucksi/Mr.Holmes">
  <img src= "https://img.shields.io/github/languages/count/Lucksi/Mr.Holmes">
  <img src = "https://visitor-badge.laobi.icu/badge?page_id=Lucksi.Mr.Holmes">
</p>

# :mag: Mr.Holmes 

**Mr.Holmes is a information gathering tool (OSINT). The main purpose is to gain information about domains,username and phone numbers with the help of public source avaiable on the internet also it use the google dorks attack for specific researchers. It also use proxies for make your requests completley anonymous and a WhoIS Api for getting more information about a domain.**
<br>

# :heavy_exclamation_mark: DISCLAIMER
**This Tool is Not 100% Accurate so it can fail somtimes. Also this tool is made for educational and research purposes only, i do not assume any kind of responsibility for any imprope use of this tool.**
<br>

#  SCREENSHOT
![Screenshot](Screenshot/Screenshot.png)

<br>

<p align = "center">
<img src = "Screenshot/Termux.png" height = "400px" width = "300px">
</p>

<br>

# :heavy_check_mark: INSTALLATION LINUX/MAC:
```bash
git clone https://github.com/Lucksi/Mr.Holmes
cd Mr.Holmes
sudo apt-get update
sudo chmod +x install.sh
sudo bash install.sh
```
<br>

# :heavy_check_mark: INSTALLATION LINUX/MAC (Venv Enviroment):
**if you encounter some errors in the python libraries installation use this method**
```bash
git clone https://github.com/Lucksi/Mr.Holmes
sudo apt-get update
cd Mr.Holmes
python3 -m venv .lib_venv
sudo chmod +x install.sh
sudo bash install.sh
source .lib_venv/bin/activate
pip3 install -r requirements.txt
python3 MrHolmes.py
```
<br>

# :heavy_check_mark: INSTALLATION WINDOWS (1°WAY)
**If you have git installed on your windows machine you can do the following commands:**
```cmd
git clone https://github.com/Lucksi/Mr.Holmes
cd Mr.Holmes
Install.cmd
```
<br>

# :heavy_check_mark: INSTALLATION WINDOWS (2° WAY):
**If you download the zip file of Mr.Holmes you should first unzip it and after that do the following commands:**
```cmd
ren Mr.Holmes-master Mr.Holmes
cd Mr.Holmes
Install.cmd
```
<br>

# :heavy_check_mark: INSTALLATION TERMUX:
```bash
pkg install proot
git clone https://github.com/Lucksi/Mr.Holmes
cd Mr.Holmes
proot -0 chmod +x install_Termux.sh
./install_Termux.sh
```
<br>

#  USAGE LINUX/MAC:
```bash
cd Mr.Holmes
sudo python3 MrHolmes.py
```

**OR, from the project root:**
```bash
cd Launchers
bash Launcher.sh
```

<br>
    
#  USAGE LINUX/MAC (Venv Environment):
```bash
cd Mr.Holmes
python3 -m venv .venv
source .venv/bin/activate
pip3 install -r requirements.txt
python3 MrHolmes.py
```

<br>

#  USAGE TERMUX/WINDOWS:
```bash
python3 MrHolmes.py
```
<br>

#  USAGE WINDOWS:
```cmd
python MrHolmes.py
```

**OR:**
```cmd
cd Launchers
Execute Win_Launcher.exe
```

<br>

# API KEY LINK:
**WhoIS API:** https://whois.whoisxmlapi.com
<br>

# :heavy_check_mark: HOW TO USE WHOIS API:

## Step 1: Get Your API Key
1. Visit **https://whois.whoisxmlapi.com**
2. Create a free account (or login if you already have one)
3. Go to **Account > API Key** section
4. Copy your API Key

## Step 2: Add API Key to Configuration
You have two options:

### Option A: Edit Configuration File
Edit the file: `Configuration/Configuration.ini`
```ini
[Settings]
Api_Key = YOUR_API_KEY_HERE
```

### Option B: Use Configuration Menu in Mr.Holmes
1. Run Mr.Holmes:
   ```bash
   python3 MrHolmes.py
   ```
2. Accept the EULA agreement
3. Select option `(4)CONFIGURATION`
4. Enter your API Key when prompted
5. The tool will save it automatically

## Step 3: Use WHOIS Features
Once your API key is configured, you can use:

### Domain/Website OSINT (Option 3)
- **WHOIS Lookup:** Get registrant information (name, organization, email, phone, address)
- **Domain Reputation:** Check if domain is malicious
- **Email Verification:** Check if email is associated with social services

### Features Available:
- 📋 **Registrant Information:** Owner details, contact info
- 📅 **Domain Dates:** Creation, update, expiration dates
- 📍 **Geographic Data:** Country, state, city, street address
- 🔒 **Domain Reputation:** Security status and threats
- ✉️ **Email Lookup:** Find which services an email is registered on

## Important Notes:
- API key can be left as `None` if you don't have one - the tool will use basic whois command instead
- Free accounts have request limits - check your account for quota
- Without API key, some advanced features may not work fully
- Keep your API key private and don't share it publicly

<br>

# SETTINGS FOLDER:
**Configuration file location:**
```
Configuration/Configuration.ini
```
<br>

# :heavy_exclamation_mark: ATTENTION
**Database is NOT available on Termux**
<br>

# :heavy_exclamation_mark: ATTENTION ON WINDOWS
**If Python and PHP won't install, you will need to download them manually**
<br>

# VERSIONS LIST:
    https://lucksi.github.io/Mr.Holmes/Pages/versions.html
<br>

# :heavy_check_mark: GUI DARK/LIGHT MODE:
```bash
cd GUI
cd Theme
edit Mode.json
write:Light=(Light-Mode)
write:Dark=(Dark-Mode) 
write:High-Contrast(High-Contrast-Mode)
```
<br>

# :heavy_check_mark: Mode.json CODE EXAMPLE:
```json
{
    "Color": {
        "Background": "Light"
    }
}
```
<br>

# :heavy_check_mark: GUI/USERNAME/PASSWORD:
```bash
cd GUI
cd Credentials
edit Login.json
write:Status=Active/Deactive
edit Users.json
write:Username=Your Username
write:Password=Your Password
```
<br>

# :heavy_check_mark: Login.json CODE EXAMPLE:
```json    
{
    "Database": {
        "Status": "Active"
    }
}
```
<br>

# :heavy_check_mark: Users.json CODE EXAMPLE
```json
{
    "Users":[
        {
            "Username": "Your Username",
            "Password": "Your Password"
        }
    ]
}
```
<br>

# :heavy_check_mark: LANGUAGE SETTINGS:
```bash
cd GUI
cd Language
edit Language.json
```
<br>

# :heavy_check_mark: Language.json CODE EXAMPLE:
```json
{
    "Language": {
        "Preference": "English"
    }
}
```
<br>

# DEFAULT USERNAME AND PASSWORD:
    Username:Admin
    Password:Qwerty123

<br>

# AVAIABLE LANGUAGES:
    Italiano 🇮🇹 
    English 🏴󠁧󠁢󠁥󠁮󠁧󠁿
    Français 🇫🇷

<br>

# ACTUAL VERSION:
## T.G.D-1.0.4

<br>

# INTERACTIVE MAP HAS BEEN MADE WITH:
**Leaflet: https://leafletjs.com**

<br>

# USERNAME ENTITIES:
**The Icons on Folder: /GUI/Icon/Entities/Site_Icon have been taken from: https://www.iconfinder.com/ all credit goes to their respective creators**

<br>

# ENCODING:
**With this version it is Possible to Encode your reports**

<br>

# DECODING:
**With this version it is Possible to Decode your reports**

<br>

# HYPOTHESIS
**This new version Permits to generate some "Hypothesis" on the subject in base of their numbers on varios social media including possible hobbies/interests (It may not be a 100% attendible)**

<br>

# EMAIL-LOOKUP:
**With this new version is possible to check if an email is connected to some specific socials/services without letting the target know it.**

<br>

# GRAPHS:
**With this new version has been added the possibility to create Graphs in order to create a schema for information scheduling.**

<br>

# EXAMPLE:

![Screenshot](Screenshot/Graph_Test.png)

<br>

# MAPS:
**With this new version has been added the possibility to create Interactive Maps.**

<br>

# EXAMPLE:

![Screenshot](Screenshot/Map_Test.png)

<br>

# DORKS:
**With this new version it is possible to search Video/Sound/Images via Dorks (1) and to effectuate specific research adding date ex '1998/01/1' or date range ex '1998/01/01-2020/12/31' (2).**

<br>

# EXAMPLE (1):

![Screenshot](Screenshot/Dorks.png)

<br>

# EXAMPLE (2):

![Screenshot](Screenshot/Dorks2.png)

<br>

# PDF:
**With this new version has been added the possibility to converte your Graphs in PDF.**

<br>

# EXAMPLE:
<p align = "center">
<img src="Screenshot/Dark_Pdf.png" height ="400px" width = "400px" border = "5px" style="border-color:white;">
</p>

<br>

# AVAILBLE PDF-THEMES:
    Light 🌕
    Dark 🌗
    High-Contrast 🌗

<br>

# FILE-TRANSFER:
**With this version it is Possible to Transfer your reports directly to Your Phone Via Qr-Code**

<br>

# FILE-TRANSFER PAGE:
<p align = "center">
<img src="Screenshot/File-Transfer.jpg" height ="500px" width = "300px" border = "5px" style="border-color:white;">
</p>

<br>

# :last_quarter_moon: DARK MODE:
![Screenshot](Screenshot/Dark_Mode.png)

<br>

<p align = "center">
<img src="Screenshot/Dark.jpg" height ="500px" width = "300px" border = "5px" style="border-color:white;">
</p>

<br>

# :full_moon: LIGHT MODE:
![Screenshot](Screenshot/Light_Mode.png)

<br>

<p align = "center">
<img src="Screenshot/Light.jpg" height ="500px" width = "300px" border = "5px" style="border-color:gray;">
</p>


<br>

# :last_quarter_moon: HIGH-CONTRAST MODE:
![Screenshot](Screenshot/High-Contrast_Mode.png)

<br>

<p align = "center">
<img src="Screenshot/High-Contrast.jpg" height ="490px" width = "300px" border = "5px" style="border-color:white;">
</p>

<hr>
<br>


## <p align = center> STARGAZERS OVER TIME 


[![Stargazers over time](https://starchart.cc/Lucksi/Mr.Holmes.svg)](https://starchart.cc/Lucksi/Mr.Holmes)

<br>

## <p align= center>MADE WITH :heart: BY LUCKSI IN :it:</p>

## <p align = center>  ORIGINAL CREATOR: <a href = "https://github.com/Lucksi">LUCA GAROFALO (Lucksi)</a></p>


## <p align = center>LICENSE: GPL-3.0 License <br>COPYRIGHT: (C) 2021-2026 Lucksi
