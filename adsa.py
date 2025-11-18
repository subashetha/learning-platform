import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import time as tm  # Renamed to avoid conflict
from itertools import combinations
from heapq import heappush, heappop

# Enhanced Chennai Metro Data with more connections
chennai_metro = {
    "stations": [
        # Blue Line
        "Wimco Nagar", "Tiruvottiyur", "Tollgate", "Kaladipet", "Thiruvottiyur Theradi",
        "Korukkupet", "Tondiarpet", "Sir Theagaraya College", "Washermanpet",
        "Mannadi", "High Court", "Chennai Central", "Government Estate",
        "LIC", "Thousand Lights", "AG-DMS", "Teynampet", "Nandanam",
        "Saidapet", "Little Mount", "Guindy", "Arignar Anna Alandur",
        "Nanganallur Road", "Meenambakkam", "Chennai Airport",
        
        # Green Line
        "Egmore", "Nehru Park", "Kilpauk", "Pachaiappas College",
        "Shenoy Nagar", "Anna Nagar East", "Anna Nagar Tower", "Thirumangalam",
        "Koyambedu", "CMBT", "Arumbakkam", "Vadapalani", "Ashok Nagar",
        "Ekkattuthangal", "St. Thomas Mount",
        
        # Additional Stations for more connections
        "Mylapore", "T Nagar", "Velachery", "Porur", "Ambattur"
    ],
    "connections": [
        # Blue Line connections
        ("Wimco Nagar", "Tiruvottiyur", 1.2, "Blue"),
        ("Tiruvottiyur", "Tollgate", 1.1, "Blue"),
        ("Tollgate", "Kaladipet", 0.9, "Blue"),
        ("Kaladipet", "Thiruvottiyur Theradi", 1.0, "Blue"),
        ("Thiruvottiyur Theradi", "Korukkupet", 1.3, "Blue"),
        ("Korukkupet", "Tondiarpet", 1.2, "Blue"),
        ("Tondiarpet", "Sir Theagaraya College", 1.4, "Blue"),
        ("Sir Theagaraya College", "Washermanpet", 1.1, "Blue"),
        ("Washermanpet", "Mannadi", 2, "Blue"),
        ("Mannadi", "High Court", 3, "Blue"),
        ("High Court", "Chennai Central", 2, "Blue"),
        ("Chennai Central", "Government Estate", 2, "Blue"),
        ("Government Estate", "LIC", 2, "Blue"),
        ("LIC", "Thousand Lights", 3, "Blue"),
        ("Thousand Lights", "AG-DMS", 2, "Blue"),
        ("AG-DMS", "Teynampet", 2, "Blue"),
        ("Teynampet", "Nandanam", 2, "Blue"),
        ("Nandanam", "Saidapet", 3, "Blue"),
        ("Saidapet", "Little Mount", 2, "Blue"),
        ("Little Mount", "Guindy", 3, "Blue"),
        ("Guindy", "Arignar Anna Alandur", 4, "Blue"),
        ("Arignar Anna Alandur", "Nanganallur Road", 3, "Blue"),
        ("Nanganallur Road", "Meenambakkam", 3, "Blue"),
        ("Meenambakkam", "Chennai Airport", 2, "Blue"),
        
        # Green Line connections
        ("Chennai Central", "Egmore", 3, "Green"),
        ("Egmore", "Nehru Park", 2, "Green"),
        ("Nehru Park", "Kilpauk", 3, "Green"),
        ("Kilpauk", "Pachaiappas College", 2, "Green"),
        ("Pachaiappas College", "Shenoy Nagar", 3, "Green"),
        ("Shenoy Nagar", "Anna Nagar East", 2, "Green"),
        ("Anna Nagar East", "Anna Nagar Tower", 2, "Green"),
        ("Anna Nagar Tower", "Thirumangalam", 2, "Green"),
        ("Thirumangalam", "Koyambedu", 3, "Green"),
        ("Koyambedu", "CMBT", 2, "Green"),
        ("CMBT", "Arumbakkam", 3, "Green"),
        ("Arumbakkam", "Vadapalani", 2, "Green"),
        ("Vadapalani", "Ashok Nagar", 2, "Green"),
        ("Ashok Nagar", "Ekkattuthangal", 3, "Green"),
        ("Ekkattuthangal", "Arignar Anna Alandur", 4, "Green"),
        ("Arignar Anna Alandur", "St. Thomas Mount", 3, "Green"),
        
        # Additional connections to create multiple routes
        ("Chennai Central", "Mylapore", 4, "Purple"),
        ("Mylapore", "T Nagar", 3, "Purple"),
        ("T Nagar", "Saidapet", 2, "Purple"),
        ("T Nagar", "Guindy", 4, "Purple"),
        ("Velachery", "St. Thomas Mount", 3, "Orange"),
        ("Velachery", "Guindy", 2, "Orange"),
        ("Porur", "Vadapalani", 5, "Pink"),
        ("Porur", "Koyambedu", 4, "Pink"),
        ("Ambattur", "Arumbakkam", 3, "Yellow"),
        ("Ambattur", "Pachaiappas College", 4, "Yellow"),
        ("Egmore", "Mylapore", 3, "Purple"),
        ("Thousand Lights", "T Nagar", 2, "Purple"),
        ("Ashok Nagar", "Velachery", 4, "Orange"),
        ("CMBT", "Porur", 5, "Pink"),
        ("Kilpauk", "Ambattur", 4, "Yellow"),
        
        # More interchange connections
        ("AG-DMS", "T Nagar", 1, "Walkway"),
        ("Guindy", "St. Thomas Mount", 2, "Walkway"),
        ("Arignar Anna Alandur", "Velachery", 1, "Walkway"),
        ("Vadapalani", "Porur", 1, "Walkway"),
        ("Arumbakkam", "Ambattur", 1, "Walkway")
    ]
}

def create_metro_graph():
    G = nx.Graph()
    for station in chennai_metro["stations"]:
        G.add_node(station)
    for connection in chennai_metro["connections"]:
        G.add_edge(connection[0], connection[1], 
                  weight=connection[2], 
                  line=connection[3],
                  time=connection[2]*2)  # Time in minutes (2 min per km)
    return G

def find_all_routes(G, source, target, max_depth=8):
    """Find all routes using modified BFS with limited depth"""
    routes = []
    queue = [(source, [source])]
    
    while queue:
        node, path = queue.pop(0)
        
        if node == target:
            routes.append(path)
            continue
            
        if len(path) >= max_depth:
            continue
            
        for neighbor in G.neighbors(node):
            if neighbor not in path:
                queue.append((neighbor, path + [neighbor]))
    
    return routes

def calculate_route_metrics(G, route):
    """Calculate distance, time, and line changes for a route"""
    distance = 0
    travel_time = 0  # Renamed from 'time' to avoid conflict
    line_changes = 0
    current_line = None
    
    for i in range(len(route)-1):
        edge_data = G[route[i]][route[i+1]]
        distance += edge_data['weight']
        travel_time += edge_data['time']
        
        if edge_data['line'] != current_line and current_line is not None:
            line_changes += 1
        current_line = edge_data['line']
    
    return distance, travel_time, line_changes

def quicksort_routes(routes):
    """Sort routes by distance using quicksort"""
    if len(routes) <= 1:
        return routes
    
    pivot = routes[len(routes)//2][1]  # Distance is at index 1
    left = [x for x in routes if x[1] < pivot]
    middle = [x for x in routes if x[1] == pivot]
    right = [x for x in routes if x[1] > pivot]
    
    return quicksort_routes(left) + middle + quicksort_routes(right)

def prims_mst_route(G, source, target):
    """Find route using Prim's MST"""
    mst = nx.minimum_spanning_tree(G, algorithm='prim')
    
    try:
        path = nx.shortest_path(mst, source=source, target=target)
        distance, travel_time, _ = calculate_route_metrics(G, path)
        return path, distance, travel_time
    except nx.NetworkXNoPath:
        return None, None, None

def tsp_branch_bound(G, stations):
    """TSP using Branch and Bound with optimization"""
    n = len(stations)
    if n <= 1:
        return stations
    
    # Create distance matrix with shortest paths
    dist_matrix = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                try:
                    dist_matrix[i][j] = nx.shortest_path_length(G, source=stations[i], target=stations[j], weight='weight')
                except:
                    dist_matrix[i][j] = float('inf')
    
    # Priority queue for branch and bound
    heap = []
    heappush(heap, (0, 0, [0]))
    min_path = None
    min_cost = float('inf')
    
    while heap:
        cost, visited, path = heappop(heap)
        current = path[-1]
        
        if len(path) == n:
            total_cost = cost + dist_matrix[current][path[0]]
            if total_cost < min_cost:
                min_cost = total_cost
                min_path = path
            continue
        
        for next_node in range(n):
            if not (visited & (1 << next_node)):
                new_cost = cost + dist_matrix[current][next_node]
                if new_cost < min_cost:
                    new_visited = visited | (1 << next_node)
                    heappush(heap, (new_cost, new_visited, path + [next_node]))
    
    return [stations[i] for i in min_path] if min_path else stations

def visualize_network(G, highlight_path=None):
    """Visualize the metro network with optional path highlighting"""
    plt.figure(figsize=(16, 12))
    pos = nx.spring_layout(G, k=0.3, seed=42)
    
    # Get unique lines for coloring
    lines = set(data['line'] for u, v, data in G.edges(data=True))
    line_colors = plt.cm.tab20(np.linspace(0, 1, len(lines)))
    line_color_map = {line: color for line, color in zip(lines, line_colors)}
    
    # Draw all edges with line colors
    for line in lines:
        edges = [(u, v) for u, v, data in G.edges(data=True) if data['line'] == line]
        nx.draw_networkx_edges(G, pos, edgelist=edges, 
                              edge_color=line_color_map[line], 
                              width=2, label=line)
    
    # Draw all nodes
    nx.draw_networkx_nodes(G, pos, node_size=300, node_color='lightgray')
    nx.draw_networkx_labels(G, pos, font_size=8)
    
    # Highlight path if provided
    if highlight_path:
        path_edges = [(highlight_path[i], highlight_path[i+1]) 
                     for i in range(len(highlight_path)-1)]
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, 
                              width=4, edge_color='red')
        nx.draw_networkx_nodes(G, pos, nodelist=highlight_path, 
                             node_color='red', node_size=500)
    
    plt.legend(title="Metro Lines", loc='upper right')
    plt.title("Chennai Metro Network", pad=20)
    plt.axis('off')
    return plt

def main():
    st.set_page_config(layout="wide", page_title="Chennai Metro Route Planner")
    
    # Sidebar for inputs
    with st.sidebar:
        st.title("🚇 Chennai Metro Planner")
        st.markdown("### Plan Your Journey")
        
        source = st.selectbox("From Station", chennai_metro["stations"])
        destination = st.selectbox("To Station", 
                                 [s for s in chennai_metro["stations"] if s != source])
        
        intermediate = st.multiselect("Via Stations (optional)", 
                                    [s for s in chennai_metro["stations"] if s not in [source, destination]])
        
        algorithm = st.radio("Routing Algorithm",
                           ["Optimal Route (All Paths)", 
                            "TSP with Intermediate Stations",
                            "Prim's MST Route"])
        
        optimize_for = st.radio("Optimize For",
                              ["Shortest Distance", "Least Time", "Fewest Transfers"])
        
        if st.button("Find Best Route", type="primary"):
            st.session_state.run_calculation = True
        else:
            st.session_state.run_calculation = False
    
    # Main content area
    st.title("Chennai Metro Route Planner")
    G = create_metro_graph()
    
    # Show full network visualization
    st.subheader("Metro Network Overview")
    st.pyplot(visualize_network(G))
    
    if st.session_state.get('run_calculation', False):
        with st.spinner("Finding optimal routes..."):
            start_time = tm.time()
            
            if algorithm == "Optimal Route (All Paths)":
                # Find all possible routes
                all_routes = find_all_routes(G, source, destination)
                
                if not all_routes:
                    st.error("No valid route found between the selected stations!")
                    return
                
                # Calculate metrics for each route
                routes_with_metrics = []
                for route in all_routes:
                    distance, travel_time, changes = calculate_route_metrics(G, route)
                    routes_with_metrics.append((route, distance, travel_time, changes))
                
                # Sort based on optimization criteria
                if optimize_for == "Shortest Distance":
                    sorted_routes = sorted(routes_with_metrics, key=lambda x: x[1])
                elif optimize_for == "Least Time":
                    sorted_routes = sorted(routes_with_metrics, key=lambda x: x[2])
                else:  # Fewest Transfers
                    sorted_routes = sorted(routes_with_metrics, key=lambda x: x[3])
                
                optimal_route, optimal_dist, optimal_time, optimal_changes = sorted_routes[0]
                alternative_routes = sorted_routes[1:4] if len(sorted_routes) > 1 else []
                
            elif algorithm == "TSP with Intermediate Stations":
                if not intermediate:
                    st.warning("Please select intermediate stations for TSP")
                    return
                    
                stations_to_visit = [source] + intermediate + [destination]
                tsp_path = tsp_branch_bound(G, stations_to_visit)
                
                if not tsp_path:
                    st.error("No valid TSP route found!")
                    return
                
                # Reconstruct full path
                full_path = []
                for i in range(len(tsp_path)-1):
                    try:
                        segment = nx.shortest_path(G, source=tsp_path[i], target=tsp_path[i+1], weight='weight')
                        full_path.extend(segment[:-1])
                    except nx.NetworkXNoPath:
                        st.error(f"No path between {tsp_path[i]} and {tsp_path[i+1]}")
                        return
                full_path.append(tsp_path[-1])
                
                optimal_route = full_path
                optimal_dist, optimal_time, optimal_changes = calculate_route_metrics(G, optimal_route)
                alternative_routes = []
                
            elif algorithm == "Prim's MST Route":
                path, dist, travel_time = prims_mst_route(G, source, destination)
                if not path:
                    st.error("No MST path found between stations!")
                    return
                
                optimal_route = path
                optimal_dist = dist
                optimal_time = travel_time
                optimal_changes = calculate_route_metrics(G, path)[2]
                alternative_routes = []
            
            computation_time = tm.time() - start_time
            
            # Store results
            st.session_state.results = {
                'optimal_route': optimal_route,
                'distance': optimal_dist,
                'time': optimal_time,
                'changes': optimal_changes,
                'algorithm': algorithm,
                'computation_time': computation_time,
                'alternative_routes': alternative_routes,
                'optimize_for': optimize_for
            }
    
    # Display results if available
    if st.session_state.get('results'):
        results = st.session_state.results
        
        # Results sidebar
        with st.sidebar:
            st.markdown("---")
            st.markdown("### Route Summary")
            st.metric("Distance", f"{results['distance']:.1f} km")
            st.metric("Estimated Time", f"{results['time']:.0f} min")
            st.metric("Line Changes", results['changes'])
            st.metric("Algorithm", results['algorithm'])
            st.metric("Computation Time", f"{results['computation_time']:.2f}s")
            
            if results['alternative_routes']:
                with st.expander("Alternative Routes"):
                    for i, (route, dist, time, changes) in enumerate(results['alternative_routes'], 1):
                        st.write(f"*Route {i}*: {dist:.1f} km, {time:.0f} min, {changes} changes")
        
        # Main results display
        st.subheader("Optimal Route Details")
        
        cols = st.columns(4)
        cols[0].metric("Optimized For", results['optimize_for'])
        cols[1].metric("Total Stops", len(results['optimal_route'])-1)
        cols[2].metric("Average Speed", f"{results['distance']/(results['time']/60):.1f} km/h")
        cols[3].metric("Efficiency", f"{results['distance']/results['time']:.3f} km/min")
        
        st.write("### Step-by-Step Directions")
        current_line = None
        for i in range(len(results['optimal_route'])-1):
            from_st = results['optimal_route'][i]
            to_st = results['optimal_route'][i+1]
            edge_data = G[from_st][to_st]
            
            if edge_data['line'] != current_line:
                st.markdown(f"🚉 *Transfer to {edge_data['line']} Line*")
                current_line = edge_data['line']
            
            st.write(f"{i+1}. {from_st} → {to_st} ({edge_data['weight']} km, {edge_data['time']} min)")
        
        st.write(f"{len(results['optimal_route'])}. {results['optimal_route'][-1]} (Destination)")
        
        # Visualizations
        st.subheader("Route Visualization")
        st.pyplot(visualize_network(G, highlight_path=results['optimal_route']))
        
        if algorithm == "Prim's MST Route":
            st.subheader("Minimum Spanning Tree")
            mst = nx.minimum_spanning_tree(G)
            plt.figure(figsize=(16, 12))
            pos = nx.spring_layout(G, seed=42)
            nx.draw(mst, pos, with_labels=True, node_size=300,
                   node_color='lightgreen', width=2, edge_color='green')
            plt.title("Prim's Minimum Spanning Tree of Chennai Metro")
            plt.axis('off')
            st.pyplot(plt)

if _name_ == "_main_":
    main()