from flask import Flask, render_template, request, jsonify
import qrcode
import os

app = Flask(__name__)

# Folder to store generated QR images
os.makedirs("static", exist_ok=True)

@app.route('/')
def home():
    return "✅ Emergency Medical Card App is running. Visit /generate to create cards."

@app.route('/generate', methods=['GET'])
def generate():
    # Sample details (you can later replace with form)
    data = {
        "Name": "John Doe",
        "Working Location": "Bhilai Plant",
        "Present Street Address": "Sector 10",
        "GP No.": "GP-321",
        "Gender": "Male",
        "Age": "32",
        "Emergency Contact No.": "9876543210",
        "Blood Group": "O+",
        "Height": "172 cm",
        "Weight": "68 kg",
        "Blood Sugar": "Normal",
        "Blood Pressure": "120/80",
        "Major Operations": "None"
    }

    # Create card URL
    card_url = request.host_url + "card?name=" + data["Name"].replace(" ", "%20")

    # Generate QR for that card URL
    img = qrcode.make(card_url)
    qr_path = os.path.join("static", f"{data['Name'].replace(' ', '_')}_qr.png")
    img.save(qr_path)

    return jsonify({
        "message": "Card generated successfully",
        "qr_image": qr_path,
        "card_url": card_url
    })

@app.route('/card')
def show_card():
    name = request.args.get("name", "Unknown Person")
    # In real app you’ll fetch details from a database or sheet
    details = {
        "Name": name,
        "Working Location": "Bhilai Plant",
        "Present Street Address": "Sector 10",
        "GP No.": "GP-321",
        "Gender": "Male",
        "Age": "32",
        "Emergency Contact No.": "9876543210",
        "Blood Group": "O+",
        "Height": "172 cm",
        "Weight": "68 kg",
        "Blood Sugar": "Normal",
        "Blood Pressure": "120/80",
        "Major Operations": "None"
    }
    return render_template("card.html", details=details)
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
