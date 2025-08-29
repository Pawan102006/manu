require('dotenv').config();
const express = require('express');
const path = require('path');
const bodyParser = require('body-parser');
const twilio = require('twilio');

const app = express();
const PORT = 3002;

// ✅ Use environment variables or hardcoded values (for now)
const accountSID = "accountSID";
const authToken = "authToken";
const fromNumber = "+fromNumber"; // ✅ FIXED: your FROM number here

const client = twilio(accountSID, authToken);

// ✅ Middleware
app.use(bodyParser.json());
app.use(express.static(path.join(__dirname))); // serve index.html from /public

// ✅ Route to send SMS
app.post('/send-sms', async (req, res) => {
  console.log("📩 Received SMS request"); 
  const { to, message } = req.body;

  if (!to || !message) {
    return res.status(400).send("❌ Missing 'to' or 'message'.");
  }

  try {
    await client.messages.create({
      body: message,
      from: fromNumber,
      to: to
    });
    console.log(`✅ SMS sent to ${to}`);
    res.send("✅ SMS sent successfully!");
  } catch (error) {
    console.error("❌ Twilio Error:", error.message);
    res.status(500).send("❌ Failed to send SMS.");
  }
});

// ✅ Start the server
app.listen(PORT, () => {
  console.log(`🚀 Server is running at: http://localhost:${PORT}`);
});
