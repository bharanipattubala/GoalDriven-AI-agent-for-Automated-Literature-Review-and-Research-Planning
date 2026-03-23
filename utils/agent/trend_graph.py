import matplotlib
matplotlib.use('Agg')  # prevents GUI backend crash
import matplotlib.pyplot as plt
import random
import os

def generate_trend_graph(topic):
    try:
        os.makedirs("static", exist_ok=True)
        years = list(range(2015, 2025))
        values = [random.randint(10, 100) for _ in years]

        plt.figure()
        plt.plot(years, values)
        plt.title(f"Research Trend in {topic}")
        plt.xlabel("Year")
        plt.ylabel("Publications")

        path = f"static/trend_{topic.replace(' ','_')}.png"
        plt.savefig(path)
        plt.close()
        return path
    except:
        return None  # Prevent crash
