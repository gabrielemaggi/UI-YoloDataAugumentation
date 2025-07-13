import argparse
from noise_data import NoiseData
from services import Services
from glob import glob
import os


parser = argparse.ArgumentParser(description="Aggiunta diversi livelli di noise all'immagine")