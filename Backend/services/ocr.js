const axios = require("axios");
const fs = require("fs");
const path = require("path");
const FormData = require("form-data");
const pdfParse = require("pdf-parse");

const extractText = async (fileName) => {
  const filePath = path.join(__dirname, "..", "uploads", fileName);
  const ext = path.extname(fileName).toLowerCase();

  try {
    let response;

    // -----------------------------
    // PDF Handling
    // -----------------------------
    if (ext === ".pdf") {
      const dataBuffer = fs.readFileSync(filePath);
      const pdfData = await pdfParse(dataBuffer);

      // For PDFs we still use text extraction first
      response = await axios.post(
        "http://127.0.0.1:5000/classify",
        {
          vendor: "",
          description: pdfData.text || ""
        }
      );

      return {
        vendor: null,
        issueDate: null,
        total: null,
        invoiceNo: null,
        category: response.data.category || "Other"
      };
    }

    // -----------------------------
    // Image Handling
    // -----------------------------
    else {
      const formData = new FormData();

      formData.append(
        "file",
        fs.createReadStream(filePath)
      );

      response = await axios.post(
        "http://127.0.0.1:5000/process-invoice",
        formData,
        {
          headers: formData.getHeaders()
        }
      );

      const data = response.data;

      return {
        vendor: data.vendor || null,
        issueDate: data.date || null,
        total: data.amount
          ? Number(data.amount)
          : null,
        invoiceNo: data.invoice_id || null,
        category: data.category || "Other"
      };
    }

  } catch (error) {
    console.error(
      "Python ML Service Error:",
      error.response?.data || error.message
    );

    throw new Error(
      "Failed to process invoice using ML service."
    );
  }
};

module.exports = extractText;