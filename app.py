from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    """Show a simple welcome page."""
    return '<h1>Hello, CP1404!</h1><p>This is my first Flask page.</p>'


@app.route('/greet')
@app.route('/greet/<name>')
def greet(name="world"):
    """Greet the user, optionally using their name."""
    return f'<h1>Hello, {name}!</h1>'

def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return celsius * 9.0 / 5 + 32

@app.route('/f/<celsius>')
def show_fahrenheit(celsius):
    """Show Fahrenheit result for the given Celsius value."""
    try:
        celsius_value = float(celsius)
    except ValueError:
        return '<p>Invalid temperature value.</p>'
    fahrenheit = celsius_to_fahrenheit(celsius_value)
    return f'<p>{celsius_value}°C is {fahrenheit:.2f}°F</p>'


if __name__ == '__main__':
    app.run(debug=True)
