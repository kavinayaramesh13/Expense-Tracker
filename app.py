
from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        description = request.form.get("description", "").strip()
        amount = request.form.get("amount", "").strip()
        category = request.form.get("category", "")

        if description and amount:
            try:
                amount = float(amount)

                if amount > 0:
                    expenses.append({
                        "description": description,
                        "amount": amount,
                        "category": category
                    })

            except ValueError:
                pass

        return redirect("/")

    total = sum(expense["amount"] for expense in expenses)

    items = "".join(
        f"""
        <tr>
            <td>{escape(expense['description'])}</td>
            <td>{escape(expense['category'])}</td>
            <td>₹{expense['amount']:.2f}</td>
        </tr>
        """
        for expense in expenses
    )

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Expense Tracker</title>
        <link rel="stylesheet"
              href="/static/style.css">
    </head>

    <body>

        <div class="container">

            <h1>Student Expense Tracker</h1>

            <p class="subtitle">
                Manage your daily expenses smartly!
            </p>

            <div class="expense-form">

                <h2>Add New Expense</h2>

                <form method="post">

                    <input
                        type="text"
                        name="description"
                        placeholder="Expense Description"
                        required
                    >

                    <input
                        type="number"
                        name="amount"
                        placeholder="Amount (₹)"
                        step="0.01"
                        min="0.01"
                        required
                    >

                    <select name="category" required>
                        <option value="">Select Category</option>
                        <option value="Food">Food</option>
                        <option value="Travel">Travel</option>
                        <option value="Education">Education</option>
                        <option value="Shopping">Shopping</option>
                        <option value="Entertainment">Entertainment</option>
                        <option value="Others">Others</option>
                    </select>

                    <button type="submit">
                        + Add Expense
                    </button>

                </form>

            </div>

            <div class="expense-list">

                <h2>My Expenses</h2>

                <table>
                    <thead>
                        <tr>
                            <th>Description</th>
                            <th>Category</th>
                            <th>Amount</th>
                        </tr>
                    </thead>

                    <tbody>
                        {items}
                    </tbody>

                </table>

                <div class="total-box">
                    <h2>
                        Total Expenses:
                        <span>₹{total:.2f}</span>
                    </h2>
                </div>

            </div>

        </div>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
