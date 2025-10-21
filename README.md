## Python Mini Projects
1️⃣ Rock-Paper-Scissors Game

Description:
Play Rock-Paper-Scissors against the computer in the terminal. Input r for Rock, p for Paper, or s for Scissors. The computer randomly picks a move. The program shows both choices using emojis and tells you who wins.

How it works:

Ask the user for a move (r, p, s).

Randomly pick a move for the computer.

Display both moves using emojis.

Determine the winner using standard rules.

Ask if the user wants to continue.

Example Output:

Rock, paper, or scissors? (r/p/s): r
You chose 
Computer chose ✂️
🎉 You win!
Continue? (y/n): y
Rock, paper, or scissors? (r/p/s): p
You chose 📃
Computer chose 🪨
🎉 You win!
Continue? (y/n): n
Thanks for playing! 👋



2️⃣ QR Code Generator

Description:
Generates a QR code from user input (text or URL) and saves it as a PNG file in the project folder.

Code (exactly what you’re using):

import qrcode

 Ask for data
data = input('Enter the text or URL: ').strip()

Ask for filename
filename = input('Enter the filename (with .png): ').strip()

 Create QR code object
qr = qrcode.QRCode(
    box_size=10,
    border=4
)
 Add data and generate QR code
qr.add_data(data)
qr.make(fit=True)

 Create image and save
image = qr.make_image(fill_color='black', back_color='white')
image.save(filename)

print('✅ QR code saved as', filename)


Example Terminal Output:

Enter the text or URL: https://piggyvest.com
Enter the filename (with .png): my_qr.png
✅ QR code saved as my_qr.png


Example QR Code Image:

Scanning this opens https://piggyvest.com.

How to Run

Windows (PowerShell/Command Prompt)

cd C:\Users\hp\Desktop\Python_mini_projects
.\venv\Scripts\activate.bat
pip install qrcode[pil]
python QR_Code_Generator.py


Mac/Linux (Terminal)

cd ~/Desktop/Python_mini_projects
python3 -m venv venv
source venv/bin/activate
pip install qrcode[pil]
python3 QR_Code_Generator.py
