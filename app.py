from flask import Flask, render_template, send_from_directory
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# Ensure 'plots' folder exists
if not os.path.exists('plots'):
    os.makedirs('plots')

# Load CSV data
df = pd.read_csv('data/sample_data.csv')

# Generate a simple plot
plt.figure(figsize=(6,4))
df.groupby('Department')['Salary'].mean().plot(kind='bar', color='skyblue')
plt.title('Average Salary by Department')
plt.ylabel('Salary')
plt.tight_layout()
plt.savefig('plots/salary_plot.png')
plt.close()

@app.route('/')
def index():
    stats = df.describe().to_html(classes='table table-striped')
    return render_template('index.html', tables=[stats], plot_url='/plots/salary_plot.png')

# ✅ Add this new route to serve images
@app.route('/plots/<path:filename>')
def get_plot(filename):
    return send_from_directory('plots', filename)

if __name__ == '__main__':
    app.run(debug=True)
