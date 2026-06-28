"use client";

import React, { useEffect, useRef } from 'react';
import cytoscape from "cytoscape";

export default function AttackGraph({ elements, onNodeClick }: { elements: cytoscape.ElementDefinition[], onNodeClick?: (node: Record<string, unknown>) => void }) {
  const containerRef = useRef(null);
  const cyRef = useRef<cytoscape.Core | null>(null);

  useEffect(() => {
    if (!containerRef.current || !elements || elements.length === 0) return;

    // Initialize Cytoscape
    const cy = cytoscape({
      container: containerRef.current,
      elements: elements,
      style: [
        {
          selector: 'node',
          style: {
            'label': 'data(label)',
            'background-color': (ele) => {
               const score = ele.data('risk_score') || 0;
               if (score > 80) return '#ef4444'; // Red for high risk
               if (score > 40) return '#f59e0b'; // Amber for medium risk
               return '#3b82f6'; // Blue for low risk/benign
            },
            'color': '#fff',
            'text-outline-color': '#000',
            'text-outline-width': 2,
            'font-size': '12px'
          }
        },
        {
          selector: 'edge',
          style: {
            'width': 2,
            'line-color': '#64748b',
            'target-arrow-color': '#64748b',
            'target-arrow-shape': 'triangle',
            'curve-style': 'bezier',
            'label': 'data(label)',
            'font-size': '10px',
            'color': '#cbd5e1',
            'text-rotation': 'autorotate'
          }
        }
      ],
      layout: {
        name: 'cose', // Force-directed
        idealEdgeLength: 100,
        nodeOverlap: 20,
        refresh: 20,
        fit: true,
        padding: 30,
        randomize: false,
        componentSpacing: 100,
        nodeRepulsion: 400000,
        edgeElasticity: 100,
        nestingFactor: 5,
        gravity: 80,
        numIter: 1000,
        initialTemp: 200,
        coolingFactor: 0.95,
        minTemp: 1.0
      }
    });

    cy.on('tap', 'node', (evt) => {
      const node = evt.target;
      if (onNodeClick) onNodeClick(node.data());
    });

    cyRef.current = cy;

    return () => {
      if (cyRef.current) cyRef.current.destroy();
    };
  }, [elements, onNodeClick]);

  return (
    <div 
      ref={containerRef} 
      style={{ width: '100%', height: '100%', minHeight: '600px', backgroundColor: '#0f172a' }}
      className="rounded-lg border border-slate-700 shadow-2xl"
    />
  );
}
