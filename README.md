
# Disaster Relief Resource Distribution System

## Project Overview

The Disaster Relief Resource Distribution System is a Python-based project designed to distribute essential resources such as food, water, and medical supplies to relief camps following a natural disaster.

The system prioritizes camps based on emergency severity, unmet resource requirements, and vulnerable population. It also considers road accessibility, distribution centre inventory, and vehicle carrying capacity.

## Objectives

- Distribute resources according to emergency priority.
- Identify the nearest accessible distribution centre.
- Manage available inventory at distribution centres.
- Allocate supplies without exceeding vehicle capacity.
- Update camp requirements after every delivery.
- Handle road blockages and stock replenishment.

## Technologies Used

- Python 3
- Dictionaries and Lists
- Functions
- Graph Data Structure
- Priority Calculation
- Conditional Statements and Loops

## Priority Calculation

The system calculates camp priority using:

P = 0.5S + 0.3R + 0.2V

Where:

  S = Emergency severity score.
  R = Percentage of required resources currently unavailable.
  V = Percentage of vulnerable people.

## Main Features

1. Camp-wise priority calculation.
2. Nearest distribution centre selection.
3. Resource allocation based on stock availability.
4. Vehicle capacity restriction.
5. Dynamic inventory updates.
6. Road blocking and unblocking.
7. Stock replenishment.
8. Final inventory and unserved requirements report.


## Project Type

Academic Python Project



