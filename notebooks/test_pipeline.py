from src.ingestion.load_data import load_data
from src.processing.clean_data import clean_cost_data, aggregate_cost
from src.anomaly.detect_anomaly import detect_anomalies
from src.llm.context_builder import build_context
from src.llm.generate_insights import get_llm_client, generate_insight

# Load data
df = load_data("data/raw/sample_cost.csv")

# Process
df_clean = clean_cost_data(df)
df_final = aggregate_cost(df_clean)

# Detect anomaly
df_anomaly = detect_anomalies(df_final)

print("📊 Data with anomalies:")
print(df_anomaly)

# Build context
contexts = build_context(df_anomaly)

print("\n🧠 Context for LLM:")
for c in contexts:
    print(c)

# LLM
client = get_llm_client()

print("\n🤖 AI Insights:\n")

for ctx in contexts:
    result = generate_insight(client, ctx)
    print("✅ Structured Output:")
    print(result)
    print("-" * 50)