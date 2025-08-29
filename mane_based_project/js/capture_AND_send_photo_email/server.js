const express = require('express');
const bodyParser = require('body-parser');
const nodemailer = require('nodemailer');
const path = require('path');

const app = express();
const PORT = 3000;

// Middleware
app.use(bodyParser.json({ limit: '50mb' }));
app.use(express.static(path.join(__dirname, 'public')));

// Email transporter
const transporter = nodemailer.createTransport({
  service: 'gmail',
  auth: {
    user: 'mail id',
    pass: 'password'
  }
});

// 📸 Photo Sender
app.post('/send-photo', async (req, res) => {
  const { to, image } = req.body;
  if (!to || !image) return res.status(400).send("Missing fields.");
  const base64 = image.replace(/^data:image\/png;base64,/, "");
  const buffer = Buffer.from(base64, 'base64');

  try {
    await transporter.sendMail({
      from: '"Photo Sender" <mailid>',
      to,
      subject: "📸 Your Captured Photo",
      text: "Here is your photo!",
      attachments: [
        { filename: "photo.png", content: buffer, contentType: "image/png" }
      ]
    });
    res.send("✅ Photo sent successfully!");
  } catch (err) {
    console.error(err);
    res.status(500).send("❌ Failed to send photo.");
  }
});

// 🎥 Video Sender
app.post('/send-video', async (req, res) => {
  const { to, video } = req.body;
  if (!to || !video) return res.status(400).send("Missing fields.");
  const base64 = video.replace(/^data:video\/webm;base64,/, "");
  const buffer = Buffer.from(base64, 'base64');

  try {
    await transporter.sendMail({
      from: '"Video Sender" <mialid>',
      to,
      subject: "🎥 Your Recorded Video",
      text: "Here is your video!",
      attachments: [
        { filename: "recording.webm", content: buffer, contentType: "video/webm" }
      ]
    });
    res.send("✅ Video sent successfully!");
  } catch (err) {
    console.error(err);
    res.status(500).send("❌ Failed to send video.");
  }
});

app.listen(PORT, () => {
  console.log(`Server running at http://localhost:${PORT}`);
});
