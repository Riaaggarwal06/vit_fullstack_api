from flask import Flask, request, jsonify

app = Flask(__name__)

FULL_NAME = "ria_aggrawal"   # your full name in lowercase with underscore
DOB = "06042004"             # replace with your dob ddmmyyyy
EMAIL = "ria.aggarwal2022@vitstudent.ac.in"    # replace with your email
ROLL_NUMBER = "22BCT0354"    # replace with your roll number

@app.route("/bfhl", methods=["POST"])
def bfhl():
    try:
        data = request.get_json()
        arr = data.get("data", [])

        even_nums = []
        odd_nums = []
        alphabets = []
        special_chars = []
        total_sum = 0

        concat_chars = []

        for item in arr:
            if item.isdigit():  # numbers
                num = int(item)
                total_sum += num
                if num % 2 == 0:
                    even_nums.append(item)
                else:
                    odd_nums.append(item)
            elif item.isalpha():  # alphabets
                alphabets.append(item.upper())
                concat_chars.extend(list(item))
            else:  # special characters
                special_chars.append(item)

        # alternating caps reverse string
        concat_chars.reverse()
        concat_string = ""
        for i, ch in enumerate(concat_chars):
            concat_string += ch.upper() if i % 2 == 0 else ch.lower()

        response = {
            "is_success": True,
            "user_id": f"{FULL_NAME}_{DOB}",
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": odd_nums,
            "even_numbers": even_nums,
            "alphabets": alphabets,
            "special_characters": special_chars,
            "sum": str(total_sum),
            "concat_string": concat_string
        }

        return jsonify(response), 200

    except Exception as e:
        return jsonify({"is_success": False, "error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)

