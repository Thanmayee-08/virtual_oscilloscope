
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from scipy.fft import rfft, rfftfreq

st.set_page_config(
    page_title="Virtual Oscilloscope",
    page_icon="📟",
    layout="wide"
)

st.title("Virtual Digital Oscilloscope")
st.caption("Signal Generation | Visualization | Analysis")

# SIDEBAR CONTROLS
st.sidebar.header("Oscilloscope Controls")

waveform = st.sidebar.selectbox(
    "Signal Type",
    ["Sine", "Square", "Triangle", "Sawtooth"]
)

frequency = st.sidebar.slider(
    "Frequency (Hz)", 1, 10000, 100
)

amplitude = st.sidebar.slider(
    "Amplitude (V)", 0.1, 10.0, 5.0
)

phase = st.sidebar.slider(
    "Phase (degrees)", 0, 360, 0
)

offset = st.sidebar.slider(
    "DC Offset (V)", -5.0, 5.0, 0.0
)

noise = st.sidebar.slider(
    "Noise Level", 0.0, 2.0, 0.0
)

cycles = st.sidebar.slider(
    "Visible Cycles", 1, 20, 3
)

# SIGNAL GENERATION
fs = max(100000, frequency * 100)
duration = cycles / frequency

t = np.arange(0, duration, 1/fs)
theta = 2 * np.pi * frequency * t + np.deg2rad(phase)

if waveform == "Sine":
    signal = amplitude * np.sin(theta)

elif waveform == "Square":
    signal = amplitude * np.sign(np.sin(theta))

elif waveform == "Triangle":
    signal = amplitude * (2 / np.pi) * np.arcsin(np.sin(theta))

else:
    signal = amplitude * (
        2 * ((frequency * t + phase / 360) %
             1) - 1
    )

# ADD NOISE
rng = np.random.default_rng(42)
signal = signal + rng.normal(0, noise, len(t))

# DC OFFSET
signal = signal + offset

# MEASUREMENTS
v_max = np.max(signal)
v_min = np.min(signal)
vpp = v_max - v_min
vrms = np.sqrt(np.mean(signal**2))

# FFT ANALYSIS
fft_values = np.abs(rfft(signal - np.mean(signal)))
fft_freq = rfftfreq(len(signal), 1/fs)

if len(fft_values) > 1:
    peak_index = np.argmax(fft_values[1:]) + 1
    measured_frequency = fft_freq[peak_index]
else:
    measured_frequency = 0

# METRICS
st.subheader("Signal Measurements")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Frequency", f"{measured_frequency:.2f} Hz")
c2.metric("Peak-to-Peak", f"{vpp:.2f} V")
c3.metric("Maximum Voltage", f"{v_max:.2f} V")
c4.metric("RMS Voltage", f"{vrms:.2f} V")

# WAVEFORM DISPLAY
st.subheader("Oscilloscope Display")

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=t,
    y=signal,
    mode="lines",
    name="Input Signal",
    line=dict(color="#00E5FF", width=2)
))

fig.update_layout(
    template="plotly_dark",
    height=480,
    xaxis_title="Time (seconds)",
    yaxis_title="Voltage (V)",
    title=f"{waveform} Waveform",
    xaxis=dict(showgrid=True, gridcolor="#333333"),
    yaxis=dict(showgrid=True, gridcolor="#333333"),
    plot_bgcolor="#050B14",
    paper_bgcolor="#050B14"
)

st.plotly_chart(fig, use_container_width=True)

# FFT DISPLAY
st.subheader("Frequency Spectrum (FFT)")

fft_fig = go.Figure()

fft_fig.add_trace(go.Scatter(
    x=fft_freq,
    y=fft_values,
    mode="lines",
    line=dict(color="#FFD54F", width=2),
    name="FFT Spectrum"
))

fft_fig.update_layout(
    template="plotly_dark",
    height=350,
    xaxis_title="Frequency (Hz)",
    yaxis_title="Magnitude",
    plot_bgcolor="#050B14",
    paper_bgcolor="#050B14"
)

st.plotly_chart(fft_fig, use_container_width=True)

# ADDITIONAL INFORMATION
with st.expander("Technical Signal Information"):
    st.write(f"Sampling Frequency: {fs} Hz")
    st.write(f"Number of Samples: {len(signal)}")
    st.write(f"Signal Duration: {duration:.6f} seconds")
    st.write(f"Minimum Voltage: {v_min:.3f} V")
    st.write(f"Maximum Voltage: {v_max:.3f} V")
    st.write(f"Peak-to-Peak Voltage: {vpp:.3f} V")
    st.write(f"RMS Voltage: {vrms:.3f} V")

st.caption("Virtual Digital Oscilloscope | Engineering Mini Project")
