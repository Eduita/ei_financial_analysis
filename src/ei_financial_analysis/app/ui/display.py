
import streamlit as st
import matplotlib.pyplot as plt

def show_results(df):
    st.write("## Portfolio Performance Summary")
    st.dataframe(df)

    fig, ax = plt.subplots()
    ax.plot(df["SPY Weight"], df["Mean Return"], label="Mean Return")
    ax.plot(df["SPY Weight"], df["Sharpe"], label="Sharpe Ratio")
    ax.set_xlabel("SPY Weight")
    ax.set_title("Portfolio Performance")
    ax.legend()
    st.pyplot(fig)
