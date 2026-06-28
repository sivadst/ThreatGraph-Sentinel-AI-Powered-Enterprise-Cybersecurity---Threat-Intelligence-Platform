"use client";

import { useEffect, useState } from "react";
import AttackGraph from "../components/graph/AttackGraph";
import { Shield, Activity, AlertTriangle, Users } from "lucide-react";
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

export default function Home() {
  const [events, setEvents] = useState<Array<{id: number, timestamp: string, risk_score: number, is_alert: boolean, severity: string, event_type: string, source: string, mitre_technique?: string, mitre_tactic?: string}>>([]);
  const [graphElements, setGraphElements] = useState<cytoscape.ElementDefinition[]>([]);
  const [loading, setLoading] = useState(true);

  const fetchBackendData = async () => {
    try {
      // 1. Fetch live events
      const evtRes = await fetch("http://localhost:8000/api/v1/events");
      if (evtRes.ok) {
        const evtData = await evtRes.json();
        setEvents(evtData.items || []);
      }
      
      // 2. Refresh graph
      await fetch("http://localhost:8000/api/v1/graph/reload", { method: "POST" });
      
      // 3. Fetch graph elements
      const graphRes = await fetch("http://localhost:8000/api/v1/graph/cytoscape");
      if (graphRes.ok) {
        const graphData = await graphRes.json();
        setGraphElements(graphData || []);
      }
      
    } catch (err) {
      console.error("Failed to load live data", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchBackendData();
    const intervalId = setInterval(fetchBackendData, 10000);
    return () => clearInterval(intervalId);
  }, []);

  const chartData = events.slice(0, 50).map(e => ({
    time: new Date(e.timestamp).toLocaleTimeString(),
    risk: e.risk_score
  })).reverse();

  return (
    <div className="min-h-screen bg-slate-950 text-slate-50 p-6 font-sans">
      <header className="mb-8 flex items-center justify-between border-b border-slate-800 pb-4">
        <div className="flex items-center gap-3">
          <Shield className="w-8 h-8 text-blue-500" />
          <h1 className="text-2xl font-bold tracking-tight">ThreatGraph Sentinel</h1>
        </div>
        <div className="flex items-center gap-4 text-sm font-medium">
          <span className="flex items-center gap-2 text-emerald-400">
            <span className="relative flex h-3 w-3">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-3 w-3 bg-emerald-500"></span>
            </span>
            System Online
          </span>
          <span className="text-slate-400">admin@local</span>
        </div>
      </header>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
        <MetricCard title="Recent Events" value={events.length.toString()} icon={Activity} color="text-blue-500" />
        <MetricCard title="Active Alerts" value={events.filter(e => e.is_alert).length.toString()} icon={AlertTriangle} color="text-amber-500" />
        <MetricCard title="Critical Nodes" value={graphElements.filter(e => e.data && e.data.risk_score && typeof e.data.risk_score === "number" && e.data.risk_score > 80).length.toString()} icon={Shield} color="text-red-500" />
        <MetricCard title="Monitored Entities" value={graphElements.filter(e => e.data && !e.data.source).length.toString()} icon={Users} color="text-indigo-500" />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 flex flex-col gap-6">
          <div className="bg-slate-900 rounded-xl border border-slate-800 p-4 shadow-xl">
            <h2 className="text-lg font-semibold mb-4 text-slate-200">Attack Graph Visualization (Live)</h2>
            {loading && graphElements.length === 0 ? (
              <div className="h-[600px] flex items-center justify-center text-slate-500">Loading graph topology...</div>
            ) : (
              <AttackGraph elements={graphElements} onNodeClick={(n) => console.log(n)} />
            )}
          </div>
          
          <div className="bg-slate-900 rounded-xl border border-slate-800 p-4 shadow-xl">
            <h2 className="text-lg font-semibold mb-4 text-slate-200">Event Risk Timeline</h2>
            <div className="h-[250px] w-full">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={chartData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
                  <XAxis dataKey="time" stroke="#64748b" />
                  <YAxis stroke="#64748b" />
                  <Tooltip contentStyle={{ backgroundColor: '#0f172a', borderColor: '#334155' }} />
                  <Line type="monotone" dataKey="risk" stroke="#3b82f6" strokeWidth={2} dot={{ r: 2 }} activeDot={{ r: 4 }} />
                </LineChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>

        <div className="flex flex-col gap-6">
          <div className="bg-slate-900 rounded-xl border border-slate-800 p-4 shadow-xl flex-1">
            <h2 className="text-lg font-semibold mb-4 text-slate-200">Recent Alerts</h2>
            <div className="space-y-4 max-h-[600px] overflow-y-auto pr-2 custom-scrollbar">
              {events.filter(e => e.is_alert).slice(0, 10).map((alert) => (
                <div key={alert.id} className="p-3 rounded-lg bg-slate-800 border border-slate-700 hover:border-slate-600 transition-colors">
                  <div className="flex justify-between items-start mb-1">
                    <span className={`text-xs font-bold px-2 py-1 rounded bg-opacity-20 ${
                      alert.severity === 'Critical' ? 'text-red-400 bg-red-400' :
                      alert.severity === 'High' ? 'text-orange-400 bg-orange-400' :
                      'text-amber-400 bg-amber-400'
                    }`}>
                      {alert.severity}
                    </span>
                    <span className="text-xs text-slate-400">{new Date(alert.timestamp).toLocaleTimeString()}</span>
                  </div>
                  <h3 className="text-sm font-medium text-slate-200">{alert.event_type} - {alert.source}</h3>
                  {alert.mitre_technique && (
                    <p className="text-xs text-slate-400 mt-2 font-mono bg-slate-950 px-2 py-1 rounded inline-block border border-slate-800">
                      {alert.mitre_tactic} &rarr; {alert.mitre_technique}
                    </p>
                  )}
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

function MetricCard({ title, value, icon: Icon, color }: { title: string, value: string, icon: React.ElementType, color: string }) {
  return (
    <div className="bg-slate-900 rounded-xl border border-slate-800 p-5 shadow-xl flex items-center gap-4">
      <div className={`p-3 rounded-lg bg-slate-800/50 ${color}`}>
        <Icon className="w-6 h-6" />
      </div>
      <div>
        <h3 className="text-slate-400 text-sm font-medium">{title}</h3>
        <p className="text-2xl font-bold text-slate-100 mt-1">{value}</p>
      </div>
    </div>
  );
}
