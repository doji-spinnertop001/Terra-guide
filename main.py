import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Terra Docs | Learn the Coin Syntax",
    page_icon="🪙",
    layout="wide"
)

# Custom Styling to match the Terracoin aesthetic
st.markdown("""
    <style>
    .main {
        background-color: #0a001a;
        color: white;
    }
    .stCodeBlock {
        border: 1px solid #6a00ff;
        border-radius: 10px;
        box-shadow: 0 0 15px rgba(106, 0, 255, 0.3);
    }
    h1, h2, h3 {
        color: #a100ff !important;
        text-shadow: 0 0 10px rgba(161, 0, 255, 0.5);
    }
    .stAlert {
        background-color: #140033;
        border: 1px solid #00ff9c;
    }
    </style>
    """, unsafe_allow_html=True)

# Header Section
st.title("🪙 Welcome to Terra")
st.write("Terra is a high-performance, Mojo-inspired language designed for safety, speed, and simplicity.")

st.info("🚀 **Ready to Code?** Write and test your scripts live at [terracoin.vercel.app](https://terracoin.vercel.app)")

# Sidebar Navigation
st.sidebar.title("Documentation")
selection = st.sidebar.radio("Go to", ["Introduction", "Variables & Types", "Input/Output", "Data Structures", "Linked List Example"])

if selection == "Introduction":
    st.header("What is Terra?")
    st.write("""
    Terra combines the ease of Python with the performance of systems languages. 
    It uses a unique **Coin-based** logic system and supports strict typing through `struct` and `var` declarations.
    """)
    
    st.subheader("Basic Boilerplate")
    st.code("""
fn main():
    io.print("Hello, Terra!")
    """, language="python")

elif selection == "Variables & Types":
    st.header("Variables and Type Safety")
    st.write("Terra uses `var` for mutable variables and `let` for constants. It supports standard types like `Int`, `String`, and custom `struct` types.")
    
    st.code("""
# Variable declaration
var balance = 100
var name = "TerraUser"

# Type-specific struct
struct User:
    var id: Int
    var active: Bool
    """, language="python")

elif selection == "Input/Output":
    st.header("The IO System")
    st.write("In Terra, all console interactions are handled via the `io` module. This ensures a clean separation between logic and interface.")
    
    st.subheader("Input from Console")
    st.code("""
fn main():
    var username = io.input("Enter your name: ")
    io.print("Welcome, " + username)
    """, language="python")
    
    st.write("Unlike traditional Python `print`, Terra uses `io.print` to interface directly with the Terracoin compiler.")

elif selection == "Data Structures":
    st.header("Structs and Memory")
    st.write("Terra uses `struct` to define blueprints for objects. This is the foundation for creating complex data structures like Linked Lists and Trees.")
    
    st.code("""
struct Node:
    var data: Int
    var next: Node
    """, language="python")
    st.write("When you define a `struct`, the Terra compiler allocates space in the virtual heap for your data.")

elif selection == "Linked List Example":
    st.header("Implementing a Linked List")
    st.write("Here is how you can implement and traverse a Linked List in Terra.")
    
    st.code("""
struct Node:
    var data: Int
    var next: Node

fn main():
    # Initialize head
    var head = Node(1)
    
    # Link new nodes
    head.next = Node(2)
    head.next.next = Node(3)

    # Traverse
    var curr = head
    io.print(curr.data) # Prints 1
    
    curr = curr.next
    io.print(curr.data) # Prints 2
    """, language="python")
    
    st.success("Try running this exact code on the [Terracoin Platform](https://terracoin.vercel.app) to see the traversal in action!")

# Footer
st.divider()
st.markdown("Created with love for the Terra Community. 🪙")
st.caption("@debayan das the developer of terra • WB • India • THS • Grade 8")