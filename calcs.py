import numpy as np
import math
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mistralai import Mistral
import dotenv

dotenv.load_dotenv()

mistral_client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))


def convert_request_to_expression(user_request):
    prompt = f"""Convert the following user request into a Python math expression that uses 'x' as the variable.
The expression should be valid Python code that can be evaluated with eval().
You can use: x, math.sin(x), math.cos(x), math.tan(x), math.exp(x), math.log(x), math.sqrt(x), math.pi, math.e, and standard operators (+, -, *, /, **, parentheses).

IMPORTANT: Return ONLY the Python expression, nothing else. No explanation, no code blocks, just the expression.

User request: {user_request}

Python expression:"""

    response = mistral_client.chat.complete(
        model="mistral-large-latest",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    expression = response.choices[0].message.content.strip()
    expression = expression.replace('```python', '').replace('```', '').strip()
    return expression

def f(x):
    return x**3 - 3*x + 2


def plot_expression(expr_str, a, b, plot_file, color='blue'):
    n = 100

    x_vals = np.linspace(a, b, n + 1)

    y_vals = []
    for x in x_vals:
        y = eval(expr_str, {"math": math, "x": x, "np": np})
        y_vals.append(y)

    plt.plot(x_vals, y_vals, color=color)
    plt.savefig(plot_file)
    plt.clf()
