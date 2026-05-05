# -*- coding: utf-8 -*-
"""
Created on Wed May  6 00:13:56 2026

@author: LENOVO
"""

"""
MIS Network Optimization Project
E-Commerce Logistics: Shortest Path Analysis in Istanbul
"""

import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

def main():
    # 1. LOAD DATA
    print(">>> Step 1: Loading Data...")
    try:
        df = pd.read_csv('../data/SP_V2.csv')
        print("Data loaded successfully.\n")
    except FileNotFoundError:
        print("Error: CSV file not found. Please make sure the file is in the current directory.")
        return

    # 2. NETWORK CONSTRUCTION
    # Convert Pandas DataFrame to a NetworkX Graph
    G = nx.from_pandas_edgelist(
        df, 
        source='Source', 
        target='Destination', 
        edge_attr=['Cost (TL)', 'Distance (km)', 'Bridge Crossing']
    )
    
    print(f">>> Step 2: Network built. Nodes: {G.number_of_nodes()}, Edges: {G.number_of_edges()}\n")

    # 3. SHORTEST PATH OPTIMIZATION (DSS Approach)
    # Scenario: Routing from the new warehouse (Yenikapı) to the customer (Pendik)
    start_node = 'Yenikapı'
    target_node = 'Pendik'

    # a) Cost-Based Optimization (Managerial approach)
    path_cost = nx.shortest_path(G, source=start_node, target=target_node, weight='Cost (TL)')
    total_cost = nx.shortest_path_length(G, source=start_node, target=target_node, weight='Cost (TL)')
    # Calculate the total distance for this cost-focused route
    dist_of_cost_path = sum(G[u][v]['Distance (km)'] for u, v in zip(path_cost, path_cost[1:]))
    
    # b) Distance-Based Optimization (Operational approach)
    path_dist = nx.shortest_path(G, source=start_node, target=target_node, weight='Distance (km)')
    total_dist = nx.shortest_path_length(G, source=start_node, target=target_node, weight='Distance (km)')
    # Calculate the total cost for this distance-focused route
    cost_of_dist_path = sum(G[u][v]['Cost (TL)'] for u, v in zip(path_dist, path_dist[1:]))

    # Print DSS (Decision Support System) optimization results
    print(">>> Step 3: Optimization Results (DSS Output)")
    print(f"Target Route: {start_node} -> {target_node}")
    print("-" * 55)
    
    print(f"[COST FOCUS] Recommended Route: {' -> '.join(path_cost)}")
    print(f"   > Projected Cost: {total_cost} TL")
    print(f"   > Implied Distance: {dist_of_cost_path} km") # Trade-off data
    print("\n")
    
    print(f"[DISTANCE FOCUS] Alternative Route: {' -> '.join(path_dist)}")
    print(f"   > Projected Distance: {total_dist} km")
    print(f"   > Implied Cost: {cost_of_dist_path} TL") # Trade-off data
    print("-" * 55)
    
    # c) Final Recommendation (Managerial Decision)
    print("\n[FINAL RECOMMENDATION]")
    cost_savings = cost_of_dist_path - total_cost
    dist_penalty = dist_of_cost_path - total_dist
    
    if cost_savings > 0:
        print(f"The system recommends the [COST FOCUS] route.")
        print(f"Reasoning: By accepting a {dist_penalty} km detour, the operation avoids the high-toll route resulting in a net saving of {cost_savings} TL per trip.")
    else:
        print(f"Both routes yield similar costs. The [DISTANCE FOCUS] route is recommended for operational speed.")
    print("-" * 55)

    # 4. NETWORK VISUALIZATION
    print("\n>>> Step 4: Generating Network Map...")
    plt.figure(figsize=(14, 9)) # Slightly larger figure for clarity
    
    # Set the layout for nodes
    # Visually represent the nodes geographically
    pos = {
        'Yenikapı': (1, 1),
        'Şişli': (3, 6),
        'Beşiktaş': (4, 2),
        'Levent': (4, 8),
        'Kavacık': (7, 8),
        'Üsküdar': (6, 4),
        'Kadıköy': (6, 1),
        'Ümraniye': (9, 5),
        'Ataşehir': (9, 2),
        'Maltepe': (11, -1),
        'Pendik': (14, -1)
    }

    # Draw nodes and labels - Increased node_size to 3500 to fit names
    nx.draw_networkx_nodes(G, pos, node_size=3500, node_color='lightblue', edgecolors='black')
    nx.draw_networkx_labels(G, pos, font_size=11, font_weight='bold')

    # Differentiate regular roads from bridges/tunnels
    normal_edges = [(u, v) for u, v, d in G.edges(data=True) if d['Bridge Crossing'] == 'No']
    bridge_edges = [(u, v) for u, v, d in G.edges(data=True) if d['Bridge Crossing'] == 'Yes']

    # Draw edges
    nx.draw_networkx_edges(G, pos, edgelist=normal_edges, width=2, edge_color='gray')
    nx.draw_networkx_edges(G, pos, edgelist=bridge_edges, width=3, edge_color='red', style='dashed') # High-cost bridges as dashed red lines

    # Highlight the final optimal path (cost-based) in thick green
    path_edges = list(zip(path_cost, path_cost[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=6, edge_color='green')

    # Add cost labels to the edges
    edge_labels = nx.get_edge_attributes(G, 'Cost (TL)')
    edge_labels_formatted = {k: f"{int(v)} TL" for k, v in edge_labels.items()}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels_formatted, font_color='black', font_size=10)

    # Finalize and save the plot
    plt.title("Istanbul Logistics Network - Decision Support System (DSS)", fontsize=16, fontweight='bold')
    plt.axis('off')
    
    plt.savefig('network_visualization.png', bbox_inches='tight', dpi=300)
    print("Visualization saved as 'network_visualization.png'.")
    
    plt.show()

if __name__ == "__main__":
    main()
