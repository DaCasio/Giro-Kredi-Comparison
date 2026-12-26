from datetime import date
from decimal import Decimal, ROUND_HALF_UP, getcontext
import json

getcontext().prec = 10

DARLEHENSBETRAG = Decimal('30000.00')
START_DATUM = date(2026, 12, 15)

# Tilgungsplan: Restschuld nach der Zahlung am jeweiligen Stichtag
TILGUNGSPLAN = {
    START_DATUM: DARLEHENSBETRAG,
    date(2027, 1, 15): Decimal('29654.04'),
    date(2027, 2, 15): Decimal('29306.31'),
    date(2027, 3, 15): Decimal('28956.81'),
    date(2027, 4, 15): Decimal('28605.53'),
    date(2027, 5, 15): Decimal('28252.46'),
    date(2027, 6, 15): Decimal('27897.59'),
    date(2027, 7, 15): Decimal('27540.91'),
    date(2027, 8, 15): Decimal('27182.42'),
    date(2027, 9, 15): Decimal('26822.10'),
    date(2027, 10, 15): Decimal('26459.95'),
    date(2027, 11, 15): Decimal('26095.95'),
    date(2027, 12, 15): Decimal('25730.10'),
    date(2028, 1, 15): Decimal('25362.38'),
    date(2028, 2, 15): Decimal('24992.79'),
    date(2028, 3, 15): Decimal('24621.32'),
    date(2028, 4, 15): Decimal('24247.96'),
    date(2028, 5, 15): Decimal('23872.69'),
    date(2028, 6, 15): Decimal('23495.51'),
    date(2028, 7, 15): Decimal('23116.41'),
    date(2028, 8, 15): Decimal('22735.38'),
    date(2028, 9, 15): Decimal('22352.41'),
    date(2028, 10, 15): Decimal('21967.49'),
    date(2028, 11, 15): Decimal('21580.61'),
    date(2028, 12, 15): Decimal('21191.76'),
    date(2029, 1, 15): Decimal('20800.92'),
    date(2029, 2, 15): Decimal('20408.09'),
    date(2029, 3, 15): Decimal('20013.26'),
    date(2029, 4, 15): Decimal('19616.42'),
    date(2029, 5, 15): Decimal('19217.56'),
    date(2029, 6, 15): Decimal('18816.67'),
    date(2029, 7, 15): Decimal('18413.74'),
    date(2029, 8, 15): Decimal('18008.75'),
    date(2029, 9, 15): Decimal('17601.70'),
    date(2029, 10, 15): Decimal('17192.58'),
    date(2029, 11, 15): Decimal('16781.37'),
    date(2029, 12, 15): Decimal('16368.07'),
    date(2030, 1, 15): Decimal('15952.66'),
    date(2030, 2, 15): Decimal('15535.14'),
    date(2030, 3, 15): Decimal('15115.49'),
    date(2030, 4, 15): Decimal('14693.70'),
    date(2030, 5, 15): Decimal('14269.76'),
    date(2030, 6, 15): Decimal('13843.66'),
    date(2030, 7, 15): Decimal('13415.39'),
    date(2030, 8, 15): Decimal('12984.94'),
    date(2030, 9, 15): Decimal('12552.30'),
    date(2030, 10, 15): Decimal('12117.45'),
    date(2030, 11, 15): Decimal('11680.39'),
    date(2030, 12, 15): Decimal('11241.10'),
    date(2031, 1, 15): Decimal('10799.57'),
    date(2031, 2, 15): Decimal('10355.79'),
    date(2031, 3, 15): Decimal('9909.75'),
    date(2031, 4, 15): Decimal('9461.44'),
    date(2031, 5, 15): Decimal('9010.85'),
    date(2031, 6, 15): Decimal('8557.96'),
    date(2031, 7, 15): Decimal('8102.77'),
    date(2031, 8, 15): Decimal('7645.26'),
    date(2031, 9, 15): Decimal('7185.42'),
    date(2031, 10, 15): Decimal('6723.23'),
    date(2031, 11, 15): Decimal('6258.69'),
    date(2031, 12, 15): Decimal('5791.78'),
    date(2032, 1, 15): Decimal('5322.49'),
    date(2032, 2, 15): Decimal('4850.81'),
    date(2032, 3, 15): Decimal('4376.73'),
    date(2032, 4, 15): Decimal('3900.24'),
    date(2032, 5, 15): Decimal('3421.32'),
    date(2032, 6, 15): Decimal('2939.96'),
    date(2032, 7, 15): Decimal('2456.15'),
    date(2032, 8, 15): Decimal('1969.87'),
    date(2032, 9, 15): Decimal('1481.11'),
    date(2032, 10, 15): Decimal('989.87'),
    date(2032, 11, 15): Decimal('496.12'),
    date(2032, 12, 15): Decimal('0.00'),
}

ALLE_STICHTAGE = TILGUNGSPLAN
STICHTAGE_SORTIERT = sorted(ALLE_STICHTAGE)


def darlehens_entwicklung(target_date: date) -> Decimal:
    """Restschuld für ein beliebiges Datum, linear zwischen den Stichtagen interpoliert."""
    if target_date <= STICHTAGE_SORTIERT[0]:
        return DARLEHENSBETRAG
    if target_date >= STICHTAGE_SORTIERT[-1]:
        return Decimal('0.00')
    if target_date in ALLE_STICHTAGE:
        return ALLE_STICHTAGE[target_date]

    vorher = max(s for s in STICHTAGE_SORTIERT if s <= target_date)
    nachher = min(s for s in STICHTAGE_SORTIERT if s > target_date)

    start_wert = ALLE_STICHTAGE[vorher]
    end_wert = ALLE_STICHTAGE[nachher]
    tage_gesamt = (nachher - vorher).days
    tage_vergangen = (target_date - vorher).days
    reduktion = (start_wert - end_wert) / tage_gesamt
    return (start_wert - reduktion * tage_vergangen).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def generiere_json():
    aktueller_stand = darlehens_entwicklung(date.today())
    return {
        "frames": [
            {
                "text": f"{int(aktueller_stand)}€",
                "icon": "616",
                "goalData": {
                    "start": int(DARLEHENSBETRAG),
                    "current": int(aktueller_stand),
                    "end": 0,
                    "unit": "€"
                }
            }
        ]
    }


if __name__ == "__main__":
    with open("darlehen.json", "w") as f:
        json.dump(generiere_json(), f, indent=2, ensure_ascii=False)
    heute = date.today()
    print(f"Heute ({heute:%d.%m.%Y}): {darlehens_entwicklung(heute):.2f}€")
