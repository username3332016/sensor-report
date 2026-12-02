# Tutorial

This tutorial shows how to analyse the sample sensor data.

## 1. Create the environment

    hatch env create

## 2. Display statistics per sensor

    hatch run sensor-report summary data/sample_readings.csv

## 3. Detect abnormal temperatures

    hatch run sensor-report anomalies data/sample_readings.csv --column temperature

## 4. Generate a chart

    hatch run sensor-report plot data/sample_readings.csv --output report.png

Open report.png to see the daily average temperature per sensor.

You can also use your own CSV file with the same columns as the sample file.
