import math


def calculate_body_fat(gender, height_cm, weight_kg, neck_cm, waist_cm, hip_cm=None):
    """
    U.S. Navy Body Fat Formula
    Kişilər: %BF = 86.010 * log10(waist - neck) - 70.041 * log10(height) + 36.76
    Qadınlar: %BF = 163.205 * log10(waist + hip - neck) - 97.684 * log10(height) - 78.387
    """
    try:
        if gender == 'M':
            diff = waist_cm - neck_cm
            if diff <= 0:
                return None
            bf = (86.010 * math.log10(diff)) - (70.041 * math.log10(height_cm)) + 36.76
        else:
            if hip_cm is None:
                return None
            total = waist_cm + hip_cm - neck_cm
            if total <= 0:
                return None
            bf = (163.205 * math.log10(total)) - (97.684 * math.log10(height_cm)) - 78.387

        return round(max(0.0, min(bf, 60.0)), 2)
    except (ValueError, ZeroDivisionError):
        return None


def calculate_lbm(weight_kg, bf_percentage):
    """
    Lean Body Mass (Yağsız Bədən Kütləsi)
    LBM = Çəki * (1 - BF%/100)
    """
    if bf_percentage is None:
        return None
    try:
        lbm = weight_kg * (1 - bf_percentage / 100)
        return round(max(0.0, lbm), 2)
    except (TypeError, ZeroDivisionError):
        return None


def calculate_vtaper(shoulder_cm, waist_cm):
    """
    V-Taper Nisbəti: R = Çiyin / Bel
    Qızıl Nisbət: 1.618 (Phi)
    """
    if waist_cm <= 0:
        return None
    try:
        vtaper = shoulder_cm / waist_cm
        return round(vtaper, 3)
    except ZeroDivisionError:
        return None


def calculate_bmi(weight_kg, height_cm):
    """
    BMI = çəki(kg) / boy(m)²
    """
    if height_cm <= 0:
        return None
    try:
        height_m = height_cm / 100
        bmi = weight_kg / (height_m ** 2)
        return round(bmi, 2)
    except ZeroDivisionError:
        return None


def calculate_fat_mass(weight_kg, bf_percentage):
    """Yağ kütləsi (kg)"""
    if bf_percentage is None:
        return None
    return round(weight_kg * (bf_percentage / 100), 2)


def get_ideal_weight_range(height_cm, gender):
    """
    Devine Formulasına əsasən ideal çəki aralığı
    """
    height_in = height_cm / 2.54
    base_height_in = 60  # 5 feet = 60 inch

    if gender == 'M':
        ideal = 50 + 2.3 * (height_in - base_height_in)
    else:
        ideal = 45.5 + 2.3 * (height_in - base_height_in)

    return round(ideal - 5, 1), round(ideal + 5, 1)


def perform_all_calculations(gender, height, weight, neck, waist, shoulder, hip=None):
    """
    Bütün hesablamaları aparır və nəticəni dict formatında qaytarır
    """
    bf = calculate_body_fat(gender, height, weight, neck, waist, hip)
    lbm = calculate_lbm(weight, bf)
    vtaper = calculate_vtaper(shoulder, waist)
    bmi = calculate_bmi(weight, height)
    fat_mass = calculate_fat_mass(weight, bf)
    ideal_min, ideal_max = get_ideal_weight_range(height, gender)

    return {
        'bf_percentage': bf,
        'lbm': lbm,
        'vtaper': vtaper,
        'bmi': bmi,
        'fat_mass': fat_mass,
        'ideal_weight_min': ideal_min,
        'ideal_weight_max': ideal_max,
    }
