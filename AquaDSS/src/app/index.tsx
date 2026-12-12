import React, { useEffect, useState } from "react";
import { View, Text, StyleSheet, ScrollView, Pressable, Alert } from "react-native";

type Status = "Normal" | "Warning" | "Critical";

interface Reading {
  timestamp: string;
  do_mgL: number;
  ph: number;
  temp_C: number;
  ammonia_mgL: number;
  status: Status;
}

const THRESHOLDS = {
  do_critical: 4.0,
  do_warning: 5.0,
  ph_low: 6.5,
  ph_high: 9.0,
  temp_critical: 32.0,
  ammonia_critical: 0.5,
};

function classify(r: { do_mgL: number; ph: number; temp_C: number; ammonia_mgL: number }): Status {
  if (
    r.do_mgL < THRESHOLDS.do_critical ||
    r.ph < THRESHOLDS.ph_low ||
    r.ph > THRESHOLDS.ph_high ||
    r.temp_C > THRESHOLDS.temp_critical ||
    r.ammonia_mgL > THRESHOLDS.ammonia_critical
  ) return "Critical";
  if (r.do_mgL < THRESHOLDS.do_warning || r.temp_C > 30.0) return "Warning";
  return "Normal";
}

// IMPORTANT: initial timestamp is a static string so server and client match.
const INITIAL: Reading = {
  timestamp: "—",
  do_mgL: 6.5,
  ph: 7.4,
  temp_C: 27.0,
  ammonia_mgL: 0.1,
  status: "Normal",
};

function makeReading(prev: Reading): Reading {
  const r = {
    do_mgL: Math.max(2.0, Math.min(9.0, prev.do_mgL + (Math.random() - 0.5) * 0.9)),
    ph: Math.max(5.5, Math.min(9.5, prev.ph + (Math.random() - 0.5) * 0.3)),
    temp_C: Math.max(20, Math.min(35, prev.temp_C + (Math.random() - 0.5) * 1.0)),
    ammonia_mgL: Math.max(0.0, Math.min(1.5, prev.ammonia_mgL + (Math.random() - 0.5) * 0.08)),
  };
  return {
    ...r,
    // Timestamp filled by caller (client-only).
    timestamp: "",
    status: classify(r),
  };
}

export default function Index() {
  const [reading, setReading] = useState<Reading>(INITIAL);
  const [history, setHistory] = useState<Reading[]>([]);
  const [paused, setPaused] = useState(false);
  const [mounted, setMounted] = useState(false);

  // Ensures timestamps are only rendered after hydration.
  useEffect(() => {
    setMounted(true);
    setReading({ ...INITIAL, timestamp: new Date().toLocaleTimeString() });
  }, []);

  useEffect(() => {
    if (paused || !mounted) return;
    const id = setInterval(() => {
      setReading((prev) => {
        const next = makeReading(prev);
        next.timestamp = new Date().toLocaleTimeString();
        setHistory((h) => [next, ...h].slice(0, 20));
        return next;
      });
    }, 3000);
    return () => clearInterval(id);
  }, [paused, mounted]);

  const statusColor =
    reading.status === "Critical" ? "#C62828" :
    reading.status === "Warning"  ? "#EF6C00" : "#2E7D32";

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <Text style={styles.title}>AquaEdge DSS</Text>
      <Text style={styles.subtitle}>Edge AI water-quality monitor</Text>

      <View style={[styles.statusCard, { borderColor: statusColor }]}>
        <Text style={[styles.statusText, { color: statusColor }]}>{reading.status}</Text>
        <Text style={styles.ts}>Last update: {mounted ? reading.timestamp : "—"}</Text>
        {reading.status === "Critical" && (
          <Text style={styles.action}>ACTION: Activate aerator immediately</Text>
        )}
      </View>

      <View style={styles.grid}>
        <Metric label="Dissolved O₂" value={`${reading.do_mgL.toFixed(2)} mg/L`} />
        <Metric label="pH" value={reading.ph.toFixed(2)} />
        <Metric label="Temperature" value={`${reading.temp_C.toFixed(1)} °C`} />
        <Metric label="Ammonia (TAN)" value={`${reading.ammonia_mgL.toFixed(2)} mg/L`} />
      </View>

      <Pressable style={styles.button} onPress={() => setPaused((p) => !p)}>
        <Text style={styles.buttonText}>{paused ? "Resume stream" : "Pause stream"}</Text>
      </Pressable>

      <Pressable
        style={[styles.button, { backgroundColor: "#455A64" }]}
        onPress={() =>
          Alert.alert(
            "Edge AI Decision",
            "All classification was performed locally on-device. No cloud connection was required."
          )
        }
      >
        <Text style={styles.buttonText}>Why this decision?</Text>
      </Pressable>

      <Text style={styles.sectionTitle}>Recent history</Text>
      {history.length === 0 ? (
        <Text style={styles.empty}>Waiting for next readings…</Text>
      ) : (
        history.map((h, i) => (
          <View key={i} style={styles.row}>
            <Text style={styles.rowTs}>{h.timestamp}</Text>
            <Text style={styles.rowDo}>{h.do_mgL.toFixed(2)} mg/L</Text>
            <Text style={[styles.rowStatus, {
              color: h.status === "Critical" ? "#C62828" :
                     h.status === "Warning" ? "#EF6C00" : "#2E7D32",
            }]}>{h.status}</Text>
          </View>
        ))
      )}

      <Text style={styles.footer}>
        LoRaWAN / NB-IoT simulated uplink • Local decision engine
      </Text>
    </ScrollView>
  );
}

function Metric({ label, value }: { label: string; value: string }) {
  return (
    <View style={styles.metric}>
      <Text style={styles.metricLabel}>{label}</Text>
      <Text style={styles.metricValue}>{value}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { padding: 20, paddingTop: 60, backgroundColor: "#F5FAFF", minHeight: "100%" },
  title: { fontSize: 26, fontWeight: "bold", color: "#0D47A1" },
  subtitle: { fontSize: 14, color: "#546E7A", marginBottom: 20 },
  statusCard: { borderWidth: 3, borderRadius: 12, padding: 16, marginBottom: 20, backgroundColor: "#FFFFFF" },
  statusText: { fontSize: 24, fontWeight: "bold" },
  ts: { fontSize: 12, color: "#78909C", marginTop: 4 },
  action: { marginTop: 8, fontWeight: "600", color: "#C62828" },
  grid: { flexDirection: "row", flexWrap: "wrap", justifyContent: "space-between" },
  metric: {
    width: "48%", backgroundColor: "#FFFFFF", borderRadius: 10, padding: 12,
    marginBottom: 12, borderWidth: 1, borderColor: "#CFD8DC",
  },
  metricLabel: { fontSize: 12, color: "#546E7A" },
  metricValue: { fontSize: 18, fontWeight: "600", color: "#0D47A1", marginTop: 4 },
  button: { backgroundColor: "#1565C0", padding: 14, borderRadius: 10, alignItems: "center", marginVertical: 6 },
  buttonText: { color: "#FFFFFF", fontWeight: "600" },
  sectionTitle: { fontSize: 18, fontWeight: "600", color: "#0D47A1", marginTop: 24, marginBottom: 8 },
  empty: { color: "#78909C", fontStyle: "italic" },
  row: { flexDirection: "row", justifyContent: "space-between", paddingVertical: 8, borderBottomWidth: 1, borderBottomColor: "#ECEFF1" },
  rowTs: { fontSize: 12, color: "#78909C", flex: 1 },
  rowDo: { fontSize: 13, color: "#37474F", flex: 1, textAlign: "center" },
  rowStatus: { fontSize: 13, fontWeight: "600", flex: 1, textAlign: "right" },
  footer: { marginTop: 30, fontSize: 11, color: "#90A4AE", textAlign: "center" },
});