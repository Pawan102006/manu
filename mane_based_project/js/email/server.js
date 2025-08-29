// server.js
const express = require('express');
const nodemailer = require('nodemailer');
const bodyParser = require('body-parser');
const cors = require('cors');
const app = express();
const PORT = 3001;
const path = require('path');


app.use(cors());
app.use(bodyParser.json());
app.use(express.static(path.join(__dirname, 'public')));

// Email sender
app.post('/send-email', async (req, res) => {
  const { to, subject, message } = req.body;

  try {
    let transporter = nodemailer.createTransport({
      service: 'gmail', // or use SMTP
      auth: {
        user: 'mail id',
        pass: 'password'  // not your actual password
      }
    });

    await transporter.sendMail({
      from: '"Web Mailer" <mail id>',
      to,
      subject,
      text: message
    });

    res.send("✅ Email sent successfully!");
  } catch (error) {
    console.error("Email error:", error);
    res.status(500).send("❌ Failed to send email.");
  }
});

app.listen(PORT, () => console.log(`Server running at http://localhost:${PORT}`));
