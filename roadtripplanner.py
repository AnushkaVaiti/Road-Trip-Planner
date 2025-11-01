import streamlit as st
from collections import deque
from usstates import usa_map
from bfs import bfs_path


st.title("Road Trip Planner")
st.write("Plan your road trip across the USA!")

states = sorted(list(usa_map.keys()))
start_state = st.selectbox("Start State:", states)
#usa_maps is a dictionary. usa_map.keys() returns all the keys, which are all the states. 

#end state is the exact same code as start state
end_state = st.selectbox("End State:", states)

#create a button the user can click to run the bfs search
if st.button("Find Road Trip Route"):
    st.write(f"Finding route from {start_state} to {end_state}...")

    #write the logic that decides what happens after clicking "Find Shortest Route"
    #if the user picks the same state for start and destination, show a warning
    if start_state == end_state:
        st.warning("Start and End states cannot be the same! Please choose different states.")
    else:
        path = bfs_path(usa_map, start_state, end_state)
        st.write(" -> ".join(path))
        if path:
            st.success("Route found!")
            st.write(" -> ".join(path))
        else:
            st.error("No route found between the selected states.")

#create an interactive button for each state in the route so users can click to reveal more info about each state such as iconic places, state nicknames, or fun facts and give me fun facts about each state in a graph for all 50 states
state_facts = {
    "Alabama": "Known as the 'Heart of Dixie', Alabama was the birthplace of the civil rights movement.",
    "Alaska": "The largest U.S. state by area, Alaska is famous for its vast wilderness and the Northern Lights.",
    "Arizona": "Home to the Grand Canyon, Arizona is known for its desert landscapes and Native American history.",
    "Arkansas": "Called 'The Natural State', Arkansas is known for its beautiful mountains, caves, and rivers.",
    "California": "Known as the 'Golden State', California is famous for Hollywood, beaches, and tech innovation in Silicon Valley.",
    "Colorado": "Known for the Rocky Mountains, Colorado is popular for skiing, hiking, and outdoor recreation.",
    "Connecticut": "One of the original 13 colonies, Connecticut is known for its colonial history and Yale University.",
    "Delaware": "The first state to ratify the U.S. Constitution, Delaware is known as 'The First State'.",
    "Florida": "Famous for its theme parks like Disney World, Florida is also known as the 'Sunshine State'.",
    "Georgia": "Known as the 'Peach State', Georgia is famous for peaches, Atlanta, and southern charm.",
    "Hawaii": "An island state in the Pacific Ocean, Hawaii is known for its beaches, volcanoes, and aloha spirit.",
    "Idaho": "Famous for its potatoes, Idaho is also known for rugged landscapes and outdoor adventures.",
    "Illinois": "Home to Chicago, Illinois is known for its deep-dish pizza and its role in U.S. political history.",
    "Indiana": "Known as the 'Hoosier State', Indiana is famous for the Indianapolis 500 car race.",
    "Iowa": "A leading corn producer, Iowa is known for its rolling plains and the Iowa State Fair.",
    "Kansas": "Located in the heart of the U.S., Kansas is known for its prairies and Wizard of Oz references.",
    "Kentucky": "Known for horse racing, bourbon, and bluegrass music, Kentucky is home to the Kentucky Derby.",
    "Louisiana": "Known for New Orleans, jazz, and Cajun and Creole cuisine, Louisiana has a rich cultural heritage.",
    "Maine": "Famous for its rocky coastline and lobster, Maine is known as 'The Pine Tree State'.",
    "Maryland": "Known for the Chesapeake Bay and blue crabs, Maryland was one of the original colonies.",
    "Massachusetts": "Home to Boston, Massachusetts played a key role in the American Revolution and higher education.",
    "Michigan": "Known as the 'Great Lakes State', Michigan is famous for its auto industry and freshwater lakes.",
    "Minnesota": "Known as the 'Land of 10,000 Lakes', Minnesota is famous for its natural beauty and friendly residents.",
    "Mississippi": "Named after the Mississippi River, the state is known for blues music and southern heritage.",
    "Missouri": "Known for the Gateway Arch in St. Louis, Missouri has a mix of Midwestern and Southern culture.",
    "Montana": "Called 'Big Sky Country', Montana is known for its open landscapes and Glacier National Park.",
    "Nebraska": "Known for its prairies and agriculture, Nebraska is home to the strategic city of Omaha.",
    "Nevada": "Home to Las Vegas, Nevada is famous for entertainment, casinos, and desert scenery.",
    "New Hampshire": "Known for its fall foliage and White Mountains, New Hampshire was one of the original colonies.",
    "New Jersey": "Known as 'The Garden State', New Jersey is famous for beaches, diners, and proximity to New York City.",
    "New Mexico": "Known for its desert landscapes, Native American culture, and the city of Santa Fe.",
    "New York": "Home to New York City, Niagara Falls, and the Adirondacks, New York is known as 'The Empire State'.",
    "North Carolina": "Known for the Outer Banks and the Blue Ridge Mountains, North Carolina has a rich colonial history.",
    "North Dakota": "Known for its Great Plains and agriculture, North Dakota has strong Native American heritage.",
    "Ohio": "Known as the 'Buckeye State', Ohio is home to aviation pioneers and a major industrial base.",
    "Oklahoma": "Known for its Native American roots, tornadoes, and country music culture.",
    "Oregon": "Famous for its forests, coastline, and Portland’s unique culture, Oregon is known as 'The Beaver State'.",
    "Pennsylvania": "Home to Philadelphia and Pittsburgh, Pennsylvania played a major role in U.S. founding history.",
    "Rhode Island": "The smallest U.S. state, Rhode Island is known for sailing, beaches, and colonial history.",
    "South Carolina": "Known for Charleston’s historic charm and beaches, South Carolina was one of the original colonies.",
    "South Dakota": "Home to Mount Rushmore, South Dakota is known for the Badlands and Native American culture.",
    "Tennessee": "Known for country music in Nashville and blues in Memphis, Tennessee has deep musical roots.",
    "Texas": "The 'Lone Star State' is known for its large size, BBQ cuisine, and rich history.",
    "Utah": "Known for its stunning national parks and the Great Salt Lake, Utah is a hub for outdoor recreation.",
    "Vermont": "Famous for maple syrup and fall foliage, Vermont is known for its small-town charm.",
    "Virginia": "Known as the 'Mother of Presidents', Virginia has deep colonial and Civil War history.",
    "Washington": "Home to Seattle, Washington is known for tech companies, coffee culture, and natural beauty.",
    "West Virginia": "Known for its mountains and coal mining, West Virginia offers scenic outdoor adventures.",
    "Wisconsin": "Known as 'America’s Dairyland', Wisconsin is famous for cheese and the Green Bay Packers.",
    "Wyoming": "Home to Yellowstone National Park, Wyoming is known for its wide-open spaces and cowboy heritage."
}

for state in states:
    if st.button(f"Fun Fact about {state}"):
        st.info(state_facts.get(state, "No fun fact available for this state."))
        
        

        