from app import create_app

# Create Flask app using factory pattern
app = create_app()

if __name__ == "__main__":
    # Run development server
    app.run(debug=True)
