# Contributing to Smart PMPML

First off, thank you for considering contributing to Smart PMPML! It's people like you that make this project better for everyone.

## 🎯 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When you create a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples** (screenshots, code snippets)
- **Describe the behavior you observed** and what you expected
- **Include your environment details** (OS, Python version, MongoDB version)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- **Use a clear and descriptive title**
- **Provide a detailed description** of the suggested enhancement
- **Explain why this enhancement would be useful**
- **List any similar features** in other applications

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Make your changes** following our coding standards
3. **Test your changes** thoroughly
4. **Update documentation** if needed
5. **Write clear commit messages**
6. **Submit a pull request**

## 💻 Development Process

### Setting Up Development Environment

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/SMART_PMPML_WEBSITE.git
cd SMART_PMPML_WEBSITE

# Install dependencies
cd backend
pip install -r requirements.txt

# Start MongoDB
net start MongoDB  # Windows
# or
sudo systemctl start mongod  # Linux/Mac

# Seed database
python seed_db.py
python create_users.py

# Run the app
python app.py
```

### Coding Standards

#### Python (Backend)
- Follow **PEP 8** style guide
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions small and focused
- Handle errors gracefully

#### HTML/CSS/JavaScript (Frontend)
- Use consistent indentation (2 or 4 spaces)
- Follow existing naming conventions
- Keep CSS organized and commented
- Use modern JavaScript (ES6+)
- Ensure responsive design

### Commit Message Guidelines

- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit first line to 72 characters
- Reference issues and pull requests

Examples:
```
Add autocomplete feature to trip planner
Fix login authentication bug (#123)
Update README with new installation steps
Refactor fare calculation logic
```

## 🧪 Testing

Before submitting a pull request:

1. **Test all features** you modified
2. **Test on different browsers** (Chrome, Firefox, Edge)
3. **Check mobile responsiveness**
4. **Verify database operations** work correctly
5. **Test with different user roles** (customer, admin, conductor)

### Manual Testing Checklist

- [ ] Login/Logout works
- [ ] Registration creates new users
- [ ] Autocomplete shows suggestions
- [ ] Pass purchase generates correct IDs
- [ ] Pass verification works
- [ ] Damage reports upload photos
- [ ] All panels accessible by correct roles
- [ ] No console errors
- [ ] Responsive on mobile

## 📁 Project Structure

```
smart-pmpml-bus-app/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── seed_db.py          # Database seeding
│   └── create_users.py     # User creation
├── frontend/
│   ├── templates/          # HTML templates
│   └── static/             # Static files
└── docs/                   # Documentation
```

## 🎨 Design Guidelines

- **Color Scheme:** Dark theme with PMPML orange (#F15A22)
- **Fonts:** Syne (headings), DM Sans (body)
- **Spacing:** Consistent padding and margins
- **Accessibility:** Ensure good contrast and keyboard navigation

## 📝 Documentation

When adding new features:

1. Update **README.md** with feature description
2. Add to appropriate documentation file
3. Include code comments for complex logic
4. Update API endpoint documentation if applicable

## 🔍 Code Review Process

All submissions require review. We use GitHub pull requests for this purpose:

1. Maintainers will review your code
2. Address any requested changes
3. Once approved, your PR will be merged
4. Your contribution will be acknowledged

## 🏆 Recognition

Contributors will be:
- Listed in the project's contributors
- Mentioned in release notes
- Acknowledged in the README (for significant contributions)

## ❓ Questions?

Feel free to:
- Open an issue for discussion
- Contact the maintainer via GitHub
- Check existing documentation

## 📜 Code of Conduct

### Our Pledge

We pledge to make participation in our project a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, gender identity and expression, level of experience, nationality, personal appearance, race, religion, or sexual identity and orientation.

### Our Standards

**Positive behavior includes:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community

**Unacceptable behavior includes:**
- Trolling, insulting/derogatory comments
- Public or private harassment
- Publishing others' private information
- Other conduct which could reasonably be considered inappropriate

## 📞 Contact

- **GitHub Issues:** [Create an issue](https://github.com/oshanmitkari/SMART_PMPML_WEBSITE/issues)
- **GitHub Profile:** [@oshanmitkari](https://github.com/oshanmitkari)

---

**Thank you for contributing to Smart PMPML! 🚌**

