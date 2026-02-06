"""
Configuration file with all GPIO pin mappings and settings
"""

# GPIO Pin Mappings (BCM numbering)
class Pins:
    # Motor Driver (L298N)
    MOTOR_LEFT_ENABLE = 17
    MOTOR_LEFT_IN1 = 27
    MOTOR_LEFT_IN2 = 22
    MOTOR_RIGHT_ENABLE = 23
    MOTOR_RIGHT_IN1 = 24
    MOTOR_RIGHT_IN2 = 25
    
    # Ultrasonic Sensors
    US_FRONT_TRIG = 5
    US_FRONT_ECHO = 6
    US_LEFT_TRIG = 7
    US_LEFT_ECHO = 8
    US_RIGHT_TRIG = 9
    US_RIGHT_ECHO = 10
    
    # PIR Motion Sensors (for UV safety)
    PIR_FRONT = 11
    PIR_REAR = 12
    PIR_LEFT = 13
    PIR_RIGHT = 14
    
    # UV System
    UV_RELAY = 15  # Controls UV power (via relay)
    UV_SHUTTER_SERVO = 16  # Controls mechanical shutter
    UV_WARNING_LED = 18    # Red warning LED
    UV_WARNING_BUZZER = 19 # Warning buzzer
    
    # Fans
    FAN1_PWM = 20
    FAN2_PWM = 21
    FAN3_PWM = 26
    
    # Camera Servos
    CAMERA_PAN_SERVO = 2
    CAMERA_TILT_SERVO = 3
    
    # Emergency Stop
    ESTOP_BUTTON = 4
    
    # I2C Addresses
    AIR_QUALITY_I2C = 0x76  # BME680
    CO2_SENSOR_I2C = 0x77   # MH-Z19B
    PARTICLE_I2C = 0x12     # PMS5003
    
# System Parameters
class Config:
    # Safety Thresholds
    MAX_UV_EXPOSURE_TIME = 300  # 5 minutes max
    MIN_SAFE_DISTANCE = 30      # 30 cm minimum distance
    UV_COOLDOWN_TIME = 60       # 60 seconds between cycles
    
    # Air Quality Thresholds
    PM25_THRESHOLD = 35         # µg/m³ (WHO standard)
    CO2_THRESHOLD = 1000        # ppm
    VOC_THRESHOLD = 500         # ppb
    
    # Movement
    BASE_SPEED = 50             # PWM duty cycle (0-100)
    TURN_SPEED = 70
    NAVIGATION_SPEED = 30
    
    # Camera Settings
    CAMERA_RESOLUTION = (1920, 1080)
    CAMERA_FRAMERATE = 30
    IMAGE_QUALITY = 95
    
    # UV Settings
    UV_INTENSITY_TARGET = 100   # µW/cm²
    UV_DISINFECTION_TIME = 180  # 3 minutes per area
    
    # File Paths
    DATA_DIR = "/home/pi/robot_data"
    IMAGES_DIR = "/home/pi/robot_data/images"
    LOGS_DIR = "/home/pi/robot_data/logs"
    DATABASE_PATH = "/home/pi/robot_data/robot.db"
    
    # Network
    SERVER_PORT = 8080
    WEBSOCKET_PORT = 8765