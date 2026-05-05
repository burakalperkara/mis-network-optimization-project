E-Commerce Logistics: Decision Support System for Urban Routing
1. Project Title
Istanbul Logistics Network - Cost Optimization & Decision Support System (DSS)

2. Problem Definition
Urban logistics in a megacity like Istanbul involves complex trade-offs between distance, travel time, and infrastructure costs. Cargo companies face significant challenges due to vehicle-specific restrictions (e.g., the ban on commercial vehicles on the 15 July Martyrs Bridge) and high-toll transit options like the Eurasia Tunnel. This project develops a Network-based Decision Support System (DSS) to evaluate these constraints and recommend the most cost-effective path for urban delivery operations.

3. Dataset Description
The logistics network is modeled using a dynamic dataset (SP_v2.csv) that reflects real-world geographical distances and current pricing structures for Istanbul.

Vehicle Profile: The routing is optimized for a commercial panel van (e.g., Toyota Proace) with a 200 kg payload.

Cost Calculation Logic:

Fuel Consumption: Calculated at a standardized rate of 5 TL per kilometer.

Infrastructure Tolls:

Eurasia Tunnel (Avrasya Tüneli): High-priority transit. (280 TL toll + mileage-based fuel).

FSM Bridge (Fatih Sultan Mehmet): Primary commercial artery. (75 TL toll + mileage-based fuel).

Geographical Constraints: Routes between the European and Asian sides (e.g., Beşiktaş to Üsküdar) are modeled based on the mandatory FSM Bridge detour (approx. 21-30 km) since the 1st Bridge is restricted for commercial transit.

4. Nodes and Edges
The network represents a high-fidelity logistics graph:

Nodes (11): Key logistics hubs and districts including Yenikapı, Şişli, Beşiktaş, Levent, Kavacık, Üsküdar, Kadıköy, Ümraniye, Ataşehir, Maltepe, and Pendik.

Edges (18): Bi-directional connections weighted by both physical distance (km) and financial impact (TL).

5. Methodology
The system utilizes the NetworkX library and Dijkstra’s Algorithm to solve the Shortest Path Problem through two distinct lenses:

Distance Focus: Minimizes the total mileage, regardless of toll costs.

Cost Focus: Minimizes total operational expenditure (Fuel + Tolls).

By comparing these two outputs, the system acts as a Decision Support System (DSS), providing management with the financial implications of each routing strategy.

6. Execution Instructions
Ensure Python 3.x is installed with the required libraries:

pip install pandas networkx matplotlib
Ensure SP_v2.csv is in the project root folder.

Run the script: python solution.py.

The system will output the DSS analysis to the console and save the visual graph as network_visualization.png.

7. Optimization Results
The system analyzed a delivery request from the Yenikapı Warehouse to Pendik:

[DISTANCE FOCUS] Scenario:

Route: Yenikapı -> Kadıköy -> Maltepe -> Pendik

Metrics: 29 km | 425 TL (Utilizes high-cost Eurasia Tunnel).

[COST FOCUS] Scenario:

Route: Yenikapı -> Şişli -> Ümraniye -> Ataşehir -> Pendik

Metrics: 49 km | 320 TL (Utilizes FSM Bridge/Çevre Yolu).

8. Managerial Interpretation
The DSS highlights that the geographically shortest path is not the most economical. By choosing the Cost-Focused Route, the fleet manager accepts a 20 km detour (increasing travel distance by approx. 69%) but avoids the extreme toll costs of the Eurasia Tunnel. This results in a net saving of 105 TL per trip.

For a logistics company performing 100 daily deliveries on this corridor, this DSS-driven optimization would prevent 315,000 TL in annual operational leakage.

9. Visualizations
The generated network map provides an immediate visual distinction:

Solid Gray Lines: Standard inner-city roads.

Dashed Red Lines: Bridge or Tunnel crossings with additional tolls.

Thick Green Path: The final optimal route recommended by the DSS.

10. Credits & Technologies
Language: Python 3

Analysis: NetworkX, Pandas

Visualization: Matplotlib

Context: Management Information Systems (MIS) Graduation Project Module
