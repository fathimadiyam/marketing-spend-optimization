import pandas as pd

df = pd.read_csv("data/marketing_spend.csv")
print(df.head())

print("\n--- DATA INFO ---")
print(df.info())

print("\n--- MISSING VALUES ---")
print(df.isna().sum())

df['Date'] = pd.to_datetime(df['Date'])
print(df.head())

print("\n--- TOTAL SPEND BY BUSINESS GROUP ---")
spend_by_bg = df.groupby('Business Group')['Spend'].sum().sort_values(ascending=False)
print(spend_by_bg)

print("\n--- CHANNEL PERFORMANCE ---")
channel_perf = df.groupby('Channel').agg({
    'Spend': 'sum',
    'Conversions': 'sum'
})

channel_perf['Cost_per_Conversion'] = channel_perf['Spend'] / channel_perf['Conversions']
print(channel_perf.sort_values('Cost_per_Conversion'))


print("\n--- LOW IMPACT CAMPAIGNS ---")
campaign_perf = df.groupby('Campaign').agg({
    'Spend': 'sum',
    'Conversions': 'sum'
}).sort_values('Conversions')

print(campaign_perf.head())

spend_by_bg.to_csv("analysis/spend_by_business_group.csv")
channel_perf.to_csv("analysis/channel_performance.csv")
campaign_perf.to_csv("analysis/campaign_performance.csv")
