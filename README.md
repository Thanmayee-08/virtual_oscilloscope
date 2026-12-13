# Virtual Digital Oscilloscope

A Python-based interactive virtual oscilloscope built using Streamlit, NumPy, Plotly, and SciPy. The application allows users to generate different electrical waveforms, visualize signals in real time, adjust signal parameters, measure voltage characteristics, and perform Frequency Spectrum Analysis using the Fast Fourier Transform (FFT).

## Project Overview

The Virtual Digital Oscilloscope is a software-based instrumentation tool designed to simulate the fundamental functionalities of a digital oscilloscope.

It provides an interactive environment where users can generate and analyze different types of electrical signals without requiring physical oscilloscope hardware.

Users can modify signal parameters through an interactive control panel and observe the corresponding waveform and frequency spectrum.

## Features

### 1. Signal Generation
Supports four fundamental waveforms:

- Sine Wave
- Square Wave
- Triangle Wave
- Sawtooth Wave

### 2. Adjustable Signal Parameters

Users can configure the following parameters:

| Parameter | Range |
|---|---|
| Frequency | 1–10,000 Hz |
| Amplitude | 0.1–10 V |
| Phase | 0–360° |
| DC Offset | -5 to +5 V |
| Noise Level | 0–2 |
| Visible Cycles | 1–20 |

### 3. Oscilloscope Visualization

- Interactive waveform visualization.
- Voltage versus time representation.
- Dynamic waveform updates.
- Dark-themed oscilloscope interface.
- Grid-based signal display.

### 4. Signal Measurements

The application calculates and displays:

- Measured Frequency (Hz)
- Peak-to-Peak Voltage (Vpp)
- Maximum Voltage (Vmax)
- RMS Voltage (Vrms)
- Minimum Voltage (Vmin)

### 5. FFT Frequency Analysis

Fast Fourier Transform (FFT) is implemented using SciPy to analyze the frequency-domain characteristics of the generated signal.

Features include:

- Frequency spectrum visualization.
- Dominant frequency identification.
- Frequency-domain signal analysis.

### 6. Technical Signal Information

The application provides additional technical information:

- Sampling Frequency
- Number of Samples
- Signal Duration
- Minimum Voltage
- Maximum Voltage
- Peak-to-Peak Voltage
- RMS Voltage

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Interactive web application |
| NumPy | Signal generation and numerical calculations |
| Plotly | Interactive waveform visualization |
| SciPy | FFT frequency analysis |

## Project Architecture

```text
Virtual-Digital-Oscilloscope/
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.9 or later
- pip package manager
- Git

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project

```bash
cd virtual_oscilloscope
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install streamlit numpy plotly scipy
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

Default local URL:

```text
http://localhost:8501
```

## Signal Processing Methodology

The application follows these fundamental signal-processing stages:

1. Select the waveform type.
2. Configure frequency, amplitude, phase, and DC offset.
3. Generate the time-domain signal using NumPy.
4. Introduce optional Gaussian noise.
5. Calculate voltage measurements.
6. Apply FFT to obtain frequency-domain information.
7. Visualize the waveform and frequency spectrum using Plotly.

## Mathematical Foundations

**Sine Wave**

\[
x(t)=A\sin(2\pi ft+\phi)
\]

**Peak-to-Peak Voltage**

\[
V_{pp}=V_{max}-V_{min}
\]

**Root Mean Square Voltage**

\[
V_{RMS}=\sqrt{\frac{1}{N}\sum_{n=1}^{N}x[n]^2}
\]

**Sampling Frequency**

\[
f_s \geq 2f_{max}
\]

The application uses a sampling frequency of at least 100 kHz, with an additional frequency-dependent sampling rate.

**Fast Fourier Transform**

FFT converts the sampled time-domain signal into its frequency-domain representation.

## Applications

- Digital Electronics Laboratory
- Signals and Systems Learning
- Digital Signal Processing Experiments
- Electrical Waveform Analysis
- Frequency-Domain Analysis
- Engineering Education and Demonstrations

## Future Enhancements

Potential improvements include:

- Dual-channel oscilloscope simulation.
- Adjustable time/div and voltage/div controls.
- Trigger level and edge triggering.
- AC/DC coupling simulation.
- Cursor-based voltage and time measurements.
- Signal comparison and overlay.
- CSV signal export.
- Signal recording and playback.
- Low-pass and high-pass filtering.
- Analog circuit simulation integration.
- Hardware interfacing with ESP32 and external ADCs.

## Learning Outcomes

This project demonstrates practical implementation of:

- Digital signal generation.
- Sampling and waveform representation.
- Voltage measurement techniques.
- RMS and peak-to-peak calculations.
- Fast Fourier Transform.
- Interactive engineering visualization.
- Python-based instrumentation development.

## Author

**Thanmayee**

B.Tech – Electronics and Communication Engineering

## License

This project is intended for educational, experimental, and engineering demonstration purposes.
