# Wiring and Controls

## The hard rule

Mains wiring is not DIY in Singapore. A new circuit or fixed point must be installed and certified by an EMA Licensed Electrical Worker (LEW). The DIY boundary is everything downstream of the isolator the LEW installs: low-voltage fans are not low voltage here (inline duct fans are 230 V appliances), so the LEW also connects the fans. You do the controls side: ESP32, sensors, 0-10 V signal wiring, which is extra-low-voltage.

## Architecture

```
[ LEW scope ]                      [ DIY scope, ELV ]
230 V supply -> RCBO -> isolator -> Fan A (supply)  <- 0-10 V --+
                              \-> Fan B (exhaust) <- 0-10 V --+-- ESP32 + DAC/PWM->0-10V
                                                              |
                                        SCD41 CO2 -- I2C -----+
                                        PMS5003 PM2.5 - UART -+ (optional)
```

## Control options

### Option A: stock fan controllers

AC Infinity Cloudline fans ship with a speed controller and temp/humidity probe. Zero code, works day one. Limits: no CO2 input, no haze logic, two separate controllers to juggle. Use this to get running, upgrade later.

### Option B: ESP32 + ESPHome (recommended)

- ESP32 reads CO2 (SCD41, NDIR) and optional PM2.5 (PMS5003).
- Two PWM outputs feed PWM-to-0-10 V converter modules, one per fan.
- ESPHome exposes everything to Home Assistant; automations can also run on-device so the system fails safe without WiFi.

Control logic:

| State | Trigger | Supply fan | Exhaust fan |
|---|---|---|---|
| Idle | CO2 < 800 ppm | low | low |
| Normal | 800-1000 ppm | medium | medium |
| Boost | > 1000 ppm for 5 min | high | high |
| Haze (PM2.5 > 55 ug/m3 outdoor or manual) | | medium + 10% | medium |
| Off-hours deep purge | 1 h before wake, cool months | medium | medium |

ESPHome sketch (starting point):

```yaml
esphome:
  name: erv-zone-1

esp32:
  board: esp32dev

i2c:
  sda: GPIO21
  scl: GPIO22

sensor:
  - platform: scd4x
    co2:
      name: "Zone 1 CO2"
      id: co2
    temperature:
      name: "Zone 1 temp"
    humidity:
      name: "Zone 1 RH"
    on_value:
      then:
        - lambda: |-
            float v = 3.5;                       // idle
            if (id(co2).state > 800)  v = 5.5;   // normal
            if (id(co2).state > 1000) v = 8.0;   // boost
            id(fan_supply).set_level(v / 10.0);
            id(fan_exhaust).set_level(v / 10.0 / 1.1);  // +10% supply bias

output:
  - platform: ledc
    pin: GPIO25
    id: fan_supply
    frequency: 1000 Hz
  - platform: ledc
    pin: GPIO26
    id: fan_exhaust
    frequency: 1000 Hz
```

The ledc PWM feeds the PWM-to-0-10 V modules; most EC fans also accept a 10 V PWM input directly, check your fan's datasheet.

### Option C: commercial CO2 demand controller

Some EC fans accept a 0-10 V input from any HVAC CO2 transmitter (e.g. a duct CO2 sensor with 0-10 V out). Simple, certified, no firmware, but no haze logic and ~S$150+ for the sensor.

## Wiring notes

- Keep ELV control wiring separate from mains runs (different conduit or 50 mm gap).
- 0-10 V runs up to ~20 m are fine with shielded pair; ground the shield at one end only.
- Add a manual override switch per zone (full speed) so a dead ESP32 never leaves bedrooms unventilated: wire it to force 10 V on both fans.
- Every zone on its own RCBO-protected point. Inline fans in humid spaces must be earthed.
- Fail-safe default: if the controller dies, fans should sit at the manual override or their last hard-set speed, not off. Configure the ESP32 to re-apply levels on boot.

## Verification

After commissioning, log CO2 in the worst bedroom for a week. Target: morning peak under ~900 ppm with doors closed and aircon on. The reference install (Panasonic Intelli-Balance 100, 4-person US home) went from 1,200-1,400 ppm mornings to ~600 ppm; expect similar.
