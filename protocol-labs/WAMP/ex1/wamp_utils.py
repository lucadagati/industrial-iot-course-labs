"""Utility helpers for WAMP examples."""

import random


def random_temperature():
    return round(random.uniform(20, 30), 2)
