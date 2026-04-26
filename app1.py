{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": []
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "source": [
        "#GEOPOLITICAL DASHBOARD"
      ],
      "metadata": {
        "id": "BvRdemkUP5wO"
      }
    },
    {
      "cell_type": "code",
      "execution_count": 16,
      "metadata": {
        "id": "x4zamHSOPNK_",
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "outputId": "110f2b89-aa15-4186-ca19-5287feda6189"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Requirement already satisfied: streamlit in /usr/local/lib/python3.12/dist-packages (1.56.0)\n",
            "Requirement already satisfied: altair!=5.4.0,!=5.4.1,<7,>=4.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (5.5.0)\n",
            "Requirement already satisfied: blinker<2,>=1.5.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (1.9.0)\n",
            "Requirement already satisfied: cachetools<8,>=5.5 in /usr/local/lib/python3.12/dist-packages (from streamlit) (6.2.6)\n",
            "Requirement already satisfied: click<9,>=7.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (8.3.2)\n",
            "Requirement already satisfied: gitpython!=3.1.19,<4,>=3.0.7 in /usr/local/lib/python3.12/dist-packages (from streamlit) (3.1.46)\n",
            "Requirement already satisfied: numpy<3,>=1.23 in /usr/local/lib/python3.12/dist-packages (from streamlit) (2.0.2)\n",
            "Requirement already satisfied: packaging>=20 in /usr/local/lib/python3.12/dist-packages (from streamlit) (26.0)\n",
            "Requirement already satisfied: pandas<4,>=1.4.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (2.2.2)\n",
            "Requirement already satisfied: pillow<13,>=7.1.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (11.3.0)\n",
            "Requirement already satisfied: pydeck<1,>=0.8.0b4 in /usr/local/lib/python3.12/dist-packages (from streamlit) (0.9.2)\n",
            "Requirement already satisfied: protobuf<8,>=3.20 in /usr/local/lib/python3.12/dist-packages (from streamlit) (5.29.6)\n",
            "Requirement already satisfied: pyarrow>=7.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (18.1.0)\n",
            "Requirement already satisfied: requests<3,>=2.27 in /usr/local/lib/python3.12/dist-packages (from streamlit) (2.32.4)\n",
            "Requirement already satisfied: tenacity<10,>=8.1.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (9.1.4)\n",
            "Requirement already satisfied: toml<2,>=0.10.1 in /usr/local/lib/python3.12/dist-packages (from streamlit) (0.10.2)\n",
            "Requirement already satisfied: tornado!=6.5.0,<7,>=6.0.3 in /usr/local/lib/python3.12/dist-packages (from streamlit) (6.5.1)\n",
            "Requirement already satisfied: typing-extensions<5,>=4.10.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (4.15.0)\n",
            "Requirement already satisfied: watchdog<7,>=2.1.5 in /usr/local/lib/python3.12/dist-packages (from streamlit) (6.0.0)\n",
            "Requirement already satisfied: jinja2 in /usr/local/lib/python3.12/dist-packages (from altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (3.1.6)\n",
            "Requirement already satisfied: jsonschema>=3.0 in /usr/local/lib/python3.12/dist-packages (from altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (4.26.0)\n",
            "Requirement already satisfied: narwhals>=1.14.2 in /usr/local/lib/python3.12/dist-packages (from altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (2.19.0)\n",
            "Requirement already satisfied: gitdb<5,>=4.0.1 in /usr/local/lib/python3.12/dist-packages (from gitpython!=3.1.19,<4,>=3.0.7->streamlit) (4.0.12)\n",
            "Requirement already satisfied: python-dateutil>=2.8.2 in /usr/local/lib/python3.12/dist-packages (from pandas<4,>=1.4.0->streamlit) (2.9.0.post0)\n",
            "Requirement already satisfied: pytz>=2020.1 in /usr/local/lib/python3.12/dist-packages (from pandas<4,>=1.4.0->streamlit) (2025.2)\n",
            "Requirement already satisfied: tzdata>=2022.7 in /usr/local/lib/python3.12/dist-packages (from pandas<4,>=1.4.0->streamlit) (2026.1)\n",
            "Requirement already satisfied: charset_normalizer<4,>=2 in /usr/local/lib/python3.12/dist-packages (from requests<3,>=2.27->streamlit) (3.4.7)\n",
            "Requirement already satisfied: idna<4,>=2.5 in /usr/local/lib/python3.12/dist-packages (from requests<3,>=2.27->streamlit) (3.11)\n",
            "Requirement already satisfied: urllib3<3,>=1.21.1 in /usr/local/lib/python3.12/dist-packages (from requests<3,>=2.27->streamlit) (2.5.0)\n",
            "Requirement already satisfied: certifi>=2017.4.17 in /usr/local/lib/python3.12/dist-packages (from requests<3,>=2.27->streamlit) (2026.2.25)\n",
            "Requirement already satisfied: smmap<6,>=3.0.1 in /usr/local/lib/python3.12/dist-packages (from gitdb<5,>=4.0.1->gitpython!=3.1.19,<4,>=3.0.7->streamlit) (5.0.3)\n",
            "Requirement already satisfied: MarkupSafe>=2.0 in /usr/local/lib/python3.12/dist-packages (from jinja2->altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (3.0.3)\n",
            "Requirement already satisfied: attrs>=22.2.0 in /usr/local/lib/python3.12/dist-packages (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (26.1.0)\n",
            "Requirement already satisfied: jsonschema-specifications>=2023.03.6 in /usr/local/lib/python3.12/dist-packages (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (2025.9.1)\n",
            "Requirement already satisfied: referencing>=0.28.4 in /usr/local/lib/python3.12/dist-packages (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (0.37.0)\n",
            "Requirement already satisfied: rpds-py>=0.25.0 in /usr/local/lib/python3.12/dist-packages (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (0.30.0)\n",
            "Requirement already satisfied: six>=1.5 in /usr/local/lib/python3.12/dist-packages (from python-dateutil>=2.8.2->pandas<4,>=1.4.0->streamlit) (1.17.0)\n",
            "Requirement already satisfied: h3 in /usr/local/lib/python3.12/dist-packages (4.4.2)\n"
          ]
        }
      ],
      "source": [
        "get_ipython().system('pip install streamlit')\n",
        "get_ipython().system('pip install h3')\n",
        "import streamlit as st\n",
        "import pandas as pd\n",
        "import numpy as np\n",
        "import requests\n",
        "import pydeck as pdk\n",
        "import h3\n",
        "from transformers import pipeline"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# -----------------------------------------------------------------------------\n",
        "# 1. Dashboard Configuration and State Initialization\n",
        "# -----------------------------------------------------------------------------\n",
        "st.set_page_config(layout=\"wide\", page_title=\"Abbott Geopolitical Risk Intelligence\", page_icon=\"🌐\")\n",
        "st.title(\"🌐 Real-Time Geopolitical Risk Dashboard: Colombia Operations\")\n",
        "st.markdown(\"### Strategic Intelligence Hub for Situational Awareness & Executive Briefings\")\n",
        "\n",
        "# Corporate Footprint Coordinates (Bogota and Cali Facilities)\n",
        "abbott_facilities = [\n",
        "    {\"name\": \"Bogota Facility\", \"lat\": 4.7110, \"lon\": -74.0721},\n",
        "    {\"name\": \"Cali Distribution Center\", \"lat\": 3.4516, \"lon\": -76.5320}\n",
        "]"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "SOe0R5oHRklK",
        "outputId": "06a4163d-1e48-43a9-9a70-50a4494acdef"
      },
      "execution_count": 17,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stderr",
          "text": [
            "2026-04-26 19:41:08.997 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.001 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.002 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.004 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.005 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.006 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.007 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# -----------------------------------------------------------------------------\n",
        "# 2. Advanced NLP Sentiment Analysis (HuggingFace FinBERT)\n",
        "# -----------------------------------------------------------------------------\n",
        "@st.cache_resource\n",
        "def load_sentiment_model():\n",
        "    \"\"\"Loads the pre-trained FinBERT model for domain-specific sentiment analysis.\"\"\"\n",
        "    # Using a financial/geopolitical tuned BERT model\n",
        "    return pipeline(\"text-classification\", model=\"ProsusAI/finbert\")\n",
        "\n",
        "sentiment_analyzer = load_sentiment_model()\n"
      ],
      "metadata": {
        "id": "4ieQvRjvR1Kb"
      },
      "execution_count": 18,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "# 3. Multidimensional Data Acquisition Pipelines\n",
        "# -----------------------------------------------------------------------------\n",
        "@st.cache_data(ttl=3600)\n",
        "def fetch_gnews_data(api_key, query=\"Colombia\"):\n",
        "    \"\"\"Ingests real-time media narratives from the GNews API.\"\"\"\n",
        "    url = f\"https://gnews.io/api/v4/search?q={query}&lang=en&max=20&apikey={api_key}\"\n",
        "    try:\n",
        "        response = requests.get(url)\n",
        "        data = response.json()\n",
        "        articles = data.get(\"articles\",)\n",
        "        df = pd.DataFrame(articles)\n",
        "        if not df.empty:\n",
        "            # Execute NLP Sentiment Analysis on article titles\n",
        "            df = df['title'].apply(lambda x: sentiment_analyzer(x)['label'])\n",
        "            df = df['title'].apply(lambda x: sentiment_analyzer(x)['score'])\n",
        "            # Map FinBERT labels to numerical risk weighting (Negative = High Risk)\n",
        "            df = df.map({'negative': 0.8, 'neutral': 0.3, 'positive': 0.1})\n",
        "        return df\n",
        "    except Exception as e:\n",
        "        st.error(f\"GNews API Error: {e}\")\n",
        "        return pd.DataFrame()\n",
        "\n",
        "@st.cache_data(ttl=3600)\n",
        "def fetch_acled_conflict_data(email, api_key, country=\"Colombia\"):\n",
        "    \"\"\"Ingests empirical kinetic conflict data from the ACLED API.\"\"\"\n",
        "    # Endpoint utilizes exact query filters for country and limits response size\n",
        "    url = f\"https://api.acleddata.com/acled/read?email={email}&key={api_key}&country={country}&limit=100\"\n",
        "    try:\n",
        "        response = requests.get(url)\n",
        "        data = response.json()\n",
        "        events = data.get(\"data\",)\n",
        "        df = pd.DataFrame(events)\n",
        "        if not df.empty:\n",
        "            df['latitude'] = pd.to_numeric(df['latitude'])\n",
        "            df['longitude'] = pd.to_numeric(df['longitude'])\n",
        "            df['fatalities'] = pd.to_numeric(df['fatalities'])\n",
        "        return df\n",
        "    except Exception as e:\n",
        "        st.error(f\"ACLED API Error: {e}\")\n",
        "        return pd.DataFrame()"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "YJF8Nwr3S7f7",
        "outputId": "b848bd3a-f703-43dd-dd78-b483165ef02c"
      },
      "execution_count": 19,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stderr",
          "text": [
            "2026-04-26 19:41:09.039 No runtime found, using MemoryCacheStorageManager\n",
            "2026-04-26 19:41:09.042 No runtime found, using MemoryCacheStorageManager\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# -----------------------------------------------------------------------------\n",
        "# 4. Geospatial Processing (H3 Hexagonal Indexing)\n",
        "# -----------------------------------------------------------------------------\n",
        "def assign_h3_indices(df, lat_col='latitude', lon_col='longitude', resolution=6):\n",
        "    \"\"\"Converts raw GPS coordinates into structured H3 hexagonal indices.\"\"\"\n",
        "    if not df.empty:\n",
        "        df['h3_index'] = df.apply(lambda row: h3.geo_to_h3(row[lat_col], row[lon_col], resolution), axis=1)\n",
        "    return df\n",
        "\n",
        "def calculate_facility_proximity_risk(conflict_df, facilities, resolution=6, k_ring_size=2):\n",
        "    \"\"\"Evaluates spatial threat intersection using H3 k-ring algorithms.\"\"\"\n",
        "    alerts = []\n",
        "    for facility in facilities:\n",
        "        # Determine the origin H3 cell for the Abbott facility\n",
        "        origin_h3 = h3.geo_to_h3(facility['lat'], facility['lon'], resolution)\n",
        "        # Calculate the k-ring (radius of adjacent hexagons)\n",
        "        threat_zone = h3.k_ring(origin_h3, k_ring_size)\n",
        "\n",
        "        # Check if any empirical conflict events intersect with the facility's k-ring\n",
        "        if not conflict_df.empty:\n",
        "            intersecting_threats = conflict_df[conflict_df['h3_index'].isin(threat_zone)]\n",
        "            if not intersecting_threats.empty:\n",
        "                alerts.append({\n",
        "                    \"Facility\": facility['name'],\n",
        "                    \"Threat Count\": len(intersecting_threats),\n",
        "                    \"Max Fatalities\": intersecting_threats['fatalities'].max()\n",
        "                })\n",
        "    return pd.DataFrame(alerts)"
      ],
      "metadata": {
        "id": "dUFuD9K8TIvk"
      },
      "execution_count": 20,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "# -----------------------------------------------------------------------------\n",
        "# 5. Composite Risk Calculation (Caldara-Iacoviello & V-Dem Adaptation)\n",
        "# -----------------------------------------------------------------------------\n",
        "def calculate_composite_risk(news_df, conflict_df, vdem_baseline=45):\n",
        "    \"\"\"\n",
        "    Synthesizes media sentiment, empirical violence, and structural stability\n",
        "    into a unified 0-100 index.\n",
        "    \"\"\"\n",
        "    # 1. Weighted Sentiment Component (35%)\n",
        "    sentiment_risk = (news_df.mean() * 100) if not news_df.empty else 0\n",
        "\n",
        "    # 2. Physical Conflict Component (35%)\n",
        "    conflict_volume = len(conflict_df)\n",
        "    fatality_multiplier = conflict_df['fatalities'].sum() if not conflict_df.empty else 0\n",
        "    conflict_risk = min(100, (conflict_volume * 0.5) + (fatality_multiplier * 2))\n",
        "\n",
        "    # 3. Macro-Political Instability (V-Dem baseline inversion) (30%)\n",
        "    # Lower V-Dem score implies higher structural risk\n",
        "    structural_risk = 100 - vdem_baseline\n",
        "\n",
        "    # Composite Algorithm execution\n",
        "    composite_score = (0.35 * sentiment_risk) + (0.35 * conflict_risk) + (0.30 * structural_risk)\n",
        "    return round(composite_score, 2)"
      ],
      "metadata": {
        "id": "5SY4jAE8TTBF"
      },
      "execution_count": 21,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "# -----------------------------------------------------------------------------\n",
        "# 6. Dashboard Rendering and Visualization\n",
        "# -----------------------------------------------------------------------------\n",
        "def render_dashboard():\n",
        "    # Note: In production, API keys are securely managed via Streamlit Secrets\n",
        "    GNEWS_API_KEY = \"DEMO_KEY\"\n",
        "    ACLED_EMAIL = \"DEMO_EMAIL\"\n",
        "    ACLED_API_KEY = \"DEMO_KEY\"\n",
        "\n",
        "    # Data Execution\n",
        "    with st.spinner('Ingesting multidimensional OSINT data...'):\n",
        "        news_df = fetch_gnews_data(GNEWS_API_KEY)\n",
        "        conflict_df = fetch_acled_conflict_data(ACLED_EMAIL, ACLED_API_KEY)\n",
        "\n",
        "        if not conflict_df.empty:\n",
        "            conflict_df = assign_h3_indices(conflict_df)\n",
        "            proximity_alerts = calculate_facility_proximity_risk(conflict_df, abbott_facilities)\n",
        "        else:\n",
        "            proximity_alerts = pd.DataFrame() # Initialize if no conflict data\n",
        "\n",
        "        # Pass the 'risk_weight' Series for sentiment risk calculation\n",
        "        composite_score = calculate_composite_risk(news_df['risk_weight'] if not news_df.empty else pd.Series(), conflict_df)\n",
        "\n",
        "    # Top Level Metrics\n",
        "    col1, col2, col3, col4 = st.columns(4)\n",
        "    col1.metric(label=\"Composite Geopolitical Risk\", value=f\"{composite_score} / 100\", delta=\"+2.4 from last week\", delta_color=\"inverse\")\n",
        "    col2.metric(label=\"Active Kinetic Events (ACLED)\", value=len(conflict_df))\n",
        "    # Corrected syntax: filter by 'sentiment_label' column, assuming FinBERT labels are uppercase\n",
        "    col3.metric(label=\"Negative Sentiment Articles\", value=len(news_df[news_df['sentiment_label'] == 'NEGATIVE']) if not news_df.empty else 0)\n",
        "    col4.metric(label=\"Structural Baseline (V-Dem)\", value=\"45 (Moderate)\", help=\"Reflects long-term institutional stability.\")\n",
        "\n",
        "    # Geospatial PyDeck Visualization\n",
        "    st.markdown(\"### 🗺️ Empirical Threat Density vs. Abbott Corporate Assets\")\n",
        "\n",
        "    # Define Abbott facility layer (Blue points)\n",
        "    facility_layer = pdk.Layer(\n",
        "        \"ScatterplotLayer\",\n",
        "        data=pd.DataFrame(abbott_facilities),\n",
        "        get_position=\"[lon, lat]\",\n",
        "        get_color='[0, 0, 200, 160]', # Blue color for facilities\n",
        "        get_radius=8000,\n",
        "        pickable=True\n",
        "    )\n",
        "\n",
        "    # Define ACLED conflict layer (Red points/hexagons)\n",
        "    conflict_layer = pdk.Layer(\n",
        "        \"ScatterplotLayer\",\n",
        "        data=conflict_df,\n",
        "        get_position=\"[longitude, latitude]\",\n",
        "        get_color='[200, 30, 0, 160]', # Red color for conflicts\n",
        "        get_radius=4000,\n",
        "        pickable=True\n",
        "    )\n",
        "\n",
        "    view_state = pdk.ViewState(latitude=4.5709, longitude=-74.2973, zoom=5, pitch=45)\n",
        "    r = pdk.Deck(layers=[facility_layer, conflict_layer], initial_view_state=view_state, map_style=\"mapbox://styles/mapbox/dark-v10\", tooltip={\"text\": \"{name} \\n Fatalities: {fatalities}\"})\n",
        "    st.pydeck_chart(r)\n",
        "\n",
        "    # Detailed Analytical Tables\n",
        "    st.markdown(\"### 📊 Proximity Alerts & Analyzed Narratives\")\n",
        "    colA, colB = st.columns(2)\n",
        "    with colA:\n",
        "        st.subheader(\"H3 Intersection Alerts (k-ring)\")\n",
        "        if 'proximity_alerts' in locals() and not proximity_alerts.empty:\n",
        "            st.dataframe(proximity_alerts, use_container_width=True)\n",
        "        else:\n",
        "            st.success(\"No kinetic events detected within proximity thresholds.\")\n",
        "\n",
        "    with colB:\n",
        "        st.subheader(\"FinBERT Sentiment Analysis Feed\")\n",
        "        if not news_df.empty:\n",
        "            # Corrected syntax\n",
        "            st.dataframe(news_df.head(10), use_container_width=True)\n",
        "\n",
        "if __name__ == \"__main__\":\n",
        "    render_dashboard()"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/",
          "height": 711
        },
        "id": "a_k3qpjZTUu1",
        "outputId": "76877fd3-45e5-466a-da89-7502d082804e"
      },
      "execution_count": 22,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stderr",
          "text": [
            "2026-04-26 19:41:09.165 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.170 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.176 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.177 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.181 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.187 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.188 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.192 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.193 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.196 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.200 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.203 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.209 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.210 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.216 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.219 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.221 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.221 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.224 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.230 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.232 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.301 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.305 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.311 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.312 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.315 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.319 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.323 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.324 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.327 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.329 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.333 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.338 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.339 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.345 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.347 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.351 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.355 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.356 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 19:41:09.363 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "pip install streamlit pandas numpy requests pydeck h3 transformers."
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "IF9ncRbsUYrc",
        "outputId": "104a0837-0e44-40e9-8ff3-413faf73198b"
      },
      "execution_count": 23,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "\u001b[31mERROR: Invalid requirement: 'transformers.': Expected end or semicolon (after name and no valid version specifier)\n",
            "    transformers.\n",
            "                ^\u001b[0m\u001b[31m\n",
            "\u001b[0m"
          ]
        }
      ]
    }
  ]
}