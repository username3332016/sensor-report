import logging

import pandas as pd

logger = logging.getLogger(__name__)

REQUIRED_COLUMNS = ["timestamp", "sensor_id", "temperature", "humidity"]


def load_readings(path):
    """Lit le CSV et renvoie un DataFrame propre (dates converties, lignes invalides retirées)."""
    logger.info("Loading CSV file: %s", path)
    try:
        df = pd.read_csv(path)
    except (OSError, pd.errors.ParserError):
        logger.error("Failed to read CSV file: %s", path)
        raise
    logger.debug("Loaded %d rows", len(df))

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        logger.critical("Missing required columns: %s", missing)
        raise ValueError("Colonnes manquantes dans le CSV : " + ", ".join(missing))

    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce")
    df["humidity"] = pd.to_numeric(df["humidity"], errors="coerce")

    df = df.dropna(subset=["timestamp", "sensor_id"])
    return df.sort_values("timestamp").reset_index(drop=True)


def summary_by_sensor(df):
    """Calcule les statistiques par capteur."""
    grouped = df.groupby("sensor_id")
    result = grouped.agg(
        mesures=("timestamp", "count"),
        temp_moy=("temperature", "mean"),
        temp_min=("temperature", "min"),
        temp_max=("temperature", "max"),
        hum_moy=("humidity", "mean"),
    )
    return result.round(2)


def find_anomalies(df, column, threshold=3.0):
    """Detecte les mesures anormales avec le z-score."""
    if column not in ("temperature", "humidity"):
        raise ValueError("La colonne doit être 'temperature' ou 'humidity'.")

    anomalies = []
    for sensor, group in df.groupby("sensor_id"):
        values = group[column].dropna()
        std = values.std()
        if pd.isna(std) or std == 0:
            continue
        zscores = (values - values.mean()) / std
        outliers = group.loc[zscores[zscores.abs() > threshold].index]
        if not outliers.empty:
            logger.warning("Detected %d anomalies for sensor %s", len(outliers), sensor)
        anomalies.append(outliers)

    if not anomalies:
        return df.iloc[0:0]
    return pd.concat(anomalies).sort_values("timestamp")


def daily_mean(df, column="temperature"):
    """Calcule les moyennes journalieres par capteur."""
    tmp = df.copy()
    tmp["jour"] = tmp["timestamp"].dt.date
    return tmp.groupby(["jour", "sensor_id"])[column].mean().unstack()
