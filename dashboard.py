import streamlit as st
import pandas as pd
import plotly.express as px
import time
from analysis import DataAnalyzer

st.set_page_config(page_title="Crypto Analytics Dashboard", layout="wide")

@st.cache_data(ttl=60)
def fetch_data():
    analyzer = DataAnalyzer()
    
    total_mc = analyzer.get_total_market_cap()
    avg_mc = analyzer.get_average_market_cap()
    top_gainers = analyzer.get_top_5_gainers()
    top_volatility = analyzer.get_volatility_ranking()
    top_mc = analyzer.get_top_5_by_market_cap()
    latest_data = analyzer.get_latest_data()
    
    return {
        "total_mc": total_mc,
        "avg_mc": avg_mc,
        "top_gainers": top_gainers,
        "top_volatility": top_volatility,
        "top_mc": top_mc,
        "latest_data": latest_data
    }

def main():
    st.title("🚀 Real-Time Crypto Analytics Dashboard")
    
    try:
        data = fetch_data()
    except Exception as e:
        st.error("Run ETL pipeline first. Database connection or data missing.")
        st.error(str(e))
        return
        
    if not data["latest_data"]:
        st.warning("No data available. Please run the ETL pipeline first.")
        return
        
    st.caption(f"Last updated: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    col1, col2, col3, col4 = st.columns(4)
    
    total_mc = data["total_mc"]
    col1.metric("Total Market Cap", f"${total_mc:,.0f}" if total_mc else "$0")
    
    highest_gainer = data["top_gainers"][0] if data["top_gainers"] else ("N/A", "N/A", 0)
    col2.metric("Highest Gainer", f"{highest_gainer[0]} ({highest_gainer[1]})", f"{highest_gainer[2]:.2f}%" if len(highest_gainer)>2 else "")
    
    most_volatile = data["top_volatility"][0] if data["top_volatility"] else ("N/A", "N/A", 0)
    col3.metric("Most Volatile", f"{most_volatile[0]} ({most_volatile[1]})")
    
    latest_df = pd.DataFrame(data["latest_data"], columns=["name", "symbol", "current_price", "market_cap", "total_volume", "price_change_24h", "market_cap_rank", "volatility_score"])
    avg_price = latest_df["current_price"].mean() if not latest_df.empty else 0
    col4.metric("Average Price", f"${avg_price:,.2f}")
    
    st.markdown("---")
    
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        st.subheader("Top Coins by Market Cap")
        if data["top_mc"]:
            mc_df = pd.DataFrame(data["top_mc"], columns=["name", "symbol", "market_cap"])
            fig_mc = px.bar(mc_df, x="name", y="market_cap", title="Market Cap", text_auto='.2s')
            st.plotly_chart(fig_mc, use_container_width=True)
            
    with chart_col2:
        st.subheader("Top Gainers (24h)")
        if data["top_gainers"]:
            gainers_df = pd.DataFrame(data["top_gainers"], columns=["name", "symbol", "price_change_24h"])
            fig_gainers = px.bar(gainers_df, x="name", y="price_change_24h", title="24h Price Change (%)", 
                               color="price_change_24h", color_continuous_scale="RdYlGn")
            st.plotly_chart(fig_gainers, use_container_width=True)
            
    chart_col3, chart_col4 = st.columns(2)
    
    with chart_col3:
        st.subheader("Trading Volume (Top 10)")
        if not latest_df.empty:
            vol_df = latest_df.nlargest(10, 'total_volume')
            fig_vol = px.pie(vol_df, values='total_volume', names='name', title="Total Volume Distribution")
            st.plotly_chart(fig_vol, use_container_width=True)
            
    with chart_col4:
        st.subheader("Volatility Ranking (Top 10)")
        if not latest_df.empty:
            volat_df = latest_df.nlargest(10, 'volatility_score')
            fig_volat = px.bar(volat_df, x="name", y="volatility_score", title="Volatility Score")
            st.plotly_chart(fig_volat, use_container_width=True)
            
    st.markdown("---")
    st.subheader("Live Data Table")
    st.dataframe(latest_df, use_container_width=True)
    
    time.sleep(60)
    st.rerun()

if __name__ == "__main__":
    main()