import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import datetime

st.set_page_config(page_title="Personal Expense Analyzer", layout="wide", page_icon="💸")

st.title("💸 Personal Expense Analyzer")
st.markdown("Upload your expense data to visualize your spending, get smart insights, and predict future expenses!")

# Sidebar for file upload
st.sidebar.header("Upload Data")
uploaded_file = st.sidebar.file_uploader("Upload your Excel/CSV file", type=['xlsx', 'csv'])

if uploaded_file is not None:
    # Load data
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
            
        # Ensure correct columns exist
        required_cols = ['Date', 'Category', 'Amount']
        if not all(col in df.columns for col in required_cols):
            st.error(f"Data must contain the following columns: {', '.join(required_cols)}")
        else:
            # Data preprocessing
            df['Date'] = pd.to_datetime(df['Date'])
            df['Month'] = df['Date'].dt.to_period('M')
            
            st.subheader("Raw Data Overview")
            st.dataframe(df.head())
            
            # 1. Visualization: 3D Animation & Charts
            st.subheader("Visualizations")
            
            st.markdown("### 🌟 3D Animated Expense Explorer")
            df['Month_Str'] = df['Date'].dt.strftime('%Y-%m')
            # Sort by date so animation frames play in order
            df_sorted = df.sort_values('Date')
            fig_3d = px.scatter_3d(df_sorted, x='Category', y='Amount', z='Amount',
                                   color='Category', size='Amount', hover_name='Category',
                                   animation_frame='Month_Str',
                                   animation_group='Category',
                                   range_y=[0, df['Amount'].max() * 1.2],
                                   range_z=[0, df['Amount'].max() * 1.2],
                                   title="Interactive 3D Expense Animation (Press Play!)",
                                   color_discrete_sequence=px.colors.qualitative.Pastel)
            fig_3d.update_layout(margin=dict(l=0, r=0, b=0, t=40))
            st.plotly_chart(fig_3d, use_container_width=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### Expenses by Category")
                category_totals = df.groupby('Category')['Amount'].sum().reset_index()
                # Use pull to create a 3D-like pop out effect on the largest slice
                max_cat_idx = category_totals['Amount'].idxmax()
                pull = [0.1 if i == max_cat_idx else 0 for i in range(len(category_totals))]
                fig_pie = px.pie(category_totals, values='Amount', names='Category', hole=0.4,
                                 color_discrete_sequence=px.colors.sequential.RdBu)
                fig_pie.update_traces(pull=pull)
                st.plotly_chart(fig_pie, use_container_width=True)
                
            with col2:
                st.markdown("### Expense Trend Over Time")
                daily_totals = df.groupby('Date')['Amount'].sum().reset_index()
                fig_line = px.line(daily_totals, x='Date', y='Amount')
                st.plotly_chart(fig_line, use_container_width=True)
                
            # 2. Smart Insights (Overexpenses & Smart expense)
            st.subheader("💡 Smart Insights")
            
            # Calculate current month vs previous month
            current_month = df['Month'].max()
            prev_month = current_month - 1
            
            curr_month_df = df[df['Month'] == current_month]
            prev_month_df = df[df['Month'] == prev_month]
            
            curr_totals = curr_month_df.groupby('Category')['Amount'].sum()
            prev_totals = prev_month_df.groupby('Category')['Amount'].sum()
            
            st.markdown("""
            <style>
            .insight-card {
                padding: 20px; 
                border-radius: 15px; 
                margin-bottom: 15px; 
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                border: 1px solid rgba(255,255,255,0.5);
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            }
            .insight-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 8px 25px rgba(0,0,0,0.2);
            }
            .warning-card {
                background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
                color: #5a0000;
            }
            .success-card {
                background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
                color: #004d1a;
            }
            </style>
            """, unsafe_allow_html=True)
            
            insights_html = ""
            
            for cat in curr_totals.index:
                curr_val = curr_totals[cat]
                prev_val = prev_totals.get(cat, 0)
                
                if prev_val > 0:
                    pct_change = ((curr_val - prev_val) / prev_val) * 100
                    if pct_change > 20:
                        insights_html += f"""
                        <div class="insight-card warning-card">
                            <h4 style="margin-top: 0; color: #8a0000; font-family: sans-serif;">🚨 Overexpense Warning</h4>
                            <p style="font-size: 16px; margin-bottom: 0; font-family: sans-serif;">Your spending on <strong>{cat}</strong> increased by <strong>{pct_change:.1f}%</strong> this month. Time to keep an eye on this category!</p>
                        </div>
                        """
                    elif pct_change < -10:
                        insights_html += f"""
                        <div class="insight-card success-card">
                            <h4 style="margin-top: 0; color: #006b24; font-family: sans-serif;">✨ Smart Expense</h4>
                            <p style="font-size: 16px; margin-bottom: 0; font-family: sans-serif;">Great job! You successfully saved <strong>{abs(pct_change):.1f}%</strong> on <strong>{cat}</strong> this month.</p>
                        </div>
                        """
                        
            if not insights_html:
                st.info("Your spending is relatively stable compared to last month. Keep up the good work!")
            else:
                st.markdown(insights_html, unsafe_allow_html=True)
                    
            # 3. Future Expense Prediction
            st.subheader("🔮 Future Expense Prediction")
            
            # Prepare data for prediction (monthly totals)
            monthly_totals = df.groupby(df['Date'].dt.to_period('M'))['Amount'].sum().reset_index()
            monthly_totals['Month_Str'] = monthly_totals['Date'].astype(str)
            monthly_totals['Month_Num'] = np.arange(len(monthly_totals))
            
            if len(monthly_totals) >= 3:
                X = monthly_totals[['Month_Num']]
                y = monthly_totals['Amount']
                
                model = LinearRegression()
                model.fit(X, y)
                
                # Predict next month
                next_month_num = [[len(monthly_totals)]]
                next_month_pred = model.predict(next_month_num)[0]
                
                trend_direction = "increasing" if model.coef_[0] > 0 else "decreasing"
                
                st.metric(label="Predicted Expenses for Next Month", value=f"${next_month_pred:.2f}")
                
                st.info(f"Based on your historical data, your monthly expenses are generally **{trend_direction}**. "
                        f"This prediction is generated using Linear Regression on your past monthly spending totals.")
                
                # Visualize prediction
                fig_pred = px.bar(monthly_totals, x='Month_Str', y='Amount', title="Monthly Spending History")
                next_month_str = str(current_month + 1)
                fig_pred.add_scatter(x=[next_month_str], y=[next_month_pred], mode='markers+text', 
                                     text=['Prediction'], textposition='top center',
                                     marker=dict(color='red', size=12), name='Next Month Prediction')
                st.plotly_chart(fig_pred, use_container_width=True)
                
            else:
                st.warning("Not enough data to generate a reliable prediction. Please upload data containing at least 3 months of expenses.")

    except Exception as e:
        st.error(f"Error processing file: {e}")

else:
    st.info("Please upload an Excel or CSV file to get started.")
    st.markdown("### Expected Data Format:")
    st.markdown("- **Date**: Date of the expense (e.g., 2023-10-01)")
    st.markdown("- **Category**: Type of expense (e.g., Food, Transport)")
    st.markdown("- **Amount**: The cost (numeric)")
    st.markdown("*(Other columns like 'Description' are ignored but allowed.)*")
