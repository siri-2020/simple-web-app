import random

from flask import Flask, render_template, request
from calcs import plot_expression, convert_request_to_expression


app = Flask(__name__)

@app.route("/")
def main_page():
    plot_file = ''
    generated_expr = ''
    error_message = ''

    user_request = request.args.get('user_request', '')
    a = request.args.get('a', '0')
    b = request.args.get('b', '4')
    color = request.args.get('color', 'blue')

    if user_request.strip() != '':
        try:
            generated_expr = convert_request_to_expression(user_request)

            rnd_suffix = random.randint(1000, 9999)
            plot_file = f"plot_{rnd_suffix}.png"
            plot_expression(generated_expr, float(a), float(b), f"static/{plot_file}", color)
        except Exception as e:
            error_message = f"Error: {str(e)}"

    return render_template('plot_func.html',
                           user_request=user_request,
                           generated_expr=generated_expr,
                           a=a,
                           b=b,
                           color=color,
                           plot_file=plot_file,
                           error_message=error_message)
