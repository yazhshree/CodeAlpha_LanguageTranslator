from flask import Flask, render_template, request
from deep_translator import MyMemoryTranslator

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    translated_text = ""
    original_text = ""
    error = ""
    source = "en"
    target = "ta"

    if request.method == "POST":

        original_text = request.form.get("text", "").strip()
        source = request.form.get("source", "en")
        target = request.form.get("target", "ta")

        if not original_text:
            error = "Please enter some text!"

        elif source == target:
            error = "Choose different languages!"

        else:
            try:
                language_names = {
                    "en": "english",
                    "ta": "tamil india",
                    "hi": "hindi",
                    "fr": "french",
                    "es": "spanish"
                }

                translator = MyMemoryTranslator(
                    source=language_names[source],
                    target=language_names[target]
                )

                translated_text = translator.translate(original_text)

            except Exception as e:
                error = str(e)

    return render_template(
        "index.html",
        translated_text=translated_text,
        original_text=original_text,
        source=source,
        target=target,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)