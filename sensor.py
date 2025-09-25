from gpiozero import LightSensor

ldr = LightSensor(18) 
def get_light_level():
    value = ldr.value * 1023 
    if value > 800:
        level = "très lumineux"
    elif value > 400:
        level = "lumineux"
    else:
        level = "sombre"
    return level, int(value)