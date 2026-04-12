"""
SCHOLAR LENS — Flask Web Application
Intelligent Document Relevance Analyzer
"""

import os
import json
import uuid
from flask import Flask, request, jsonify, render_template, send_from_directory
from werkzeug.utils import secure_filename
from analyzer import extract_text_from_file, analyze

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

ALLOWED_EXTENSIONS = {'txt', 'pdf', 'docx'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze_documents():
    try:
        # Get query
        query_text = request.form.get('query_text', '').strip()
        query_file = request.files.get('query_file')

        if query_file and query_file.filename:
            filename = secure_filename(query_file.filename)
            path = os.path.join(app.config['UPLOAD_FOLDER'], f"query_{uuid.uuid4().hex}_{filename}")
            query_file.save(path)
            query_text = extract_text_from_file(path)
            os.remove(path)

        if not query_text:
            return jsonify({"error": "Please provide a query (text or file)."}), 400

        # Get documents
        doc_files = request.files.getlist('doc_files')
        documents = []

        for f in doc_files:
            if f and f.filename and allowed_file(f.filename):
                filename = secure_filename(f.filename)
                path = os.path.join(app.config['UPLOAD_FOLDER'], f"doc_{uuid.uuid4().hex}_{filename}")
                f.save(path)
                text = extract_text_from_file(path)
                os.remove(path)
                if text.strip():
                    documents.append({"name": filename, "text": text})

        if not documents:
            return jsonify({"error": "Please upload at least one document to analyze."}), 400

        # Run analysis
        output = analyze(query_text, documents)
        output["query_preview"] = query_text[:300] + ("..." if len(query_text) > 300 else "")

        return jsonify(output)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/analyze_text', methods=['POST'])
def analyze_text():
    """Endpoint for plain text input (for CLI / programmatic use)."""
    try:
        data = request.get_json()
        query_text = data.get('query', '')
        documents = data.get('documents', [])  # list of {"name": ..., "text": ...}

        if not query_text:
            return jsonify({"error": "No query provided."}), 400
        if not documents:
            return jsonify({"error": "No documents provided."}), 400

        output = analyze(query_text, documents)
        return jsonify(output)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
