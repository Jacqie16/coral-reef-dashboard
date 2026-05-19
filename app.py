from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# HOME PAGE

@app.route("/")
def home():

    return render_template("index.html")


# DASHBOARD PAGE

@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("coral_data.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM coral_health")

    data = cursor.fetchall()

    conn.close()

    years = []

    coral_cover = []

    temperatures = []

    salinity = []

    nitrate = []

    reef_status = []

    for row in data:

        years.append(row[0])

        coral_cover.append(row[1])

        temperatures.append(row[2])

        salinity.append(row[3])

        nitrate.append(row[4])

        reef_status.append(row[5])

    # WARNING SYSTEM

    latest_coral_value = coral_cover[-1]

    if latest_coral_value > 55:

        reef_warning = "Healthy"

    elif latest_coral_value >= 45:

        reef_warning = "Moderate Risk"

    else:

        reef_warning = "Critical Condition"

    return render_template(

        "dashboard.html",

        reef_warning=reef_warning,

        years=years,

        coral_cover=coral_cover,

        temperatures=temperatures,

        salinity=salinity,

        nitrate=nitrate,

        reef_status=reef_status,

        latest_coral=coral_cover[-1],

        latest_temp=temperatures[-1],

        latest_salinity=salinity[-1],

        latest_nitrate=nitrate[-1]

    )


# INFORMATION PAGE

@app.route("/info")
def info():

    return render_template("info.html")


# ANALYZER PAGE

@app.route("/analyzer", methods=["GET", "POST"])
def analyzer():

    result = None

    recommendation = None

    reef_score = None

    if request.method == "POST":

        coral_cover = float(request.form["coral_cover"])

        temperature = float(request.form["temperature"])

        salinity = float(request.form["salinity"])

        nitrate = float(request.form["nitrate"])

        # REEF HEALTH SCORE SYSTEM

        reef_score = 100

        # CORAL COVER IMPACT

        if coral_cover < 40:

            reef_score -= 40

        elif coral_cover < 55:

            reef_score -= 20

        # TEMPERATURE IMPACT

        if temperature > 31:

            reef_score -= 30

        elif temperature > 29:

            reef_score -= 15

        # NITRATE IMPACT

        if nitrate > 1.5:

            reef_score -= 25

        elif nitrate > 1.0:

            reef_score -= 10

        # SALINITY IMPACT

        if salinity > 36 or salinity < 30:

            reef_score -= 15

        # PREVENT NEGATIVE SCORE

        if reef_score < 0:

            reef_score = 0

        # CLASSIFICATION SYSTEM

        if reef_score >= 80:

            result = "Healthy Condition"

            recommendation = """
            The reef ecosystem appears stable and healthy.
            Continue conservation efforts, marine monitoring,
            and sustainable tourism practices.
            """

        elif reef_score >= 60:

            result = "Moderate Risk"

            recommendation = """
            Environmental stress is beginning to affect the reef.
            Reduce pollution and strengthen ecosystem monitoring.
            """

        elif reef_score >= 40:

            result = "High Risk"

            recommendation = """
            Coral reef degradation is increasing.
            Limit tourism activity and begin rehabilitation programs.
            """

        else:

            result = "Critical Condition"

            recommendation = """
            Immediate conservation action is required.
            Reduce pollution sources, implement coral restoration,
            and increase environmental protection measures immediately.
            """

    return render_template(

        "analyzer.html",

        result=result,

        recommendation=recommendation,

        reef_score=reef_score

    )


if __name__ == "__main__":

    app.run(debug=True)