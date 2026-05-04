# HCI Assignment Proposal: Redesigning the Zara Malaysia Online Experience

**Subject:** CT026-3-2-HCI / Human Computer Interaction  
**Topic:** Interface Redesign for Zara Malaysia (https://www.zara.com/my/)  
**Stage:** First Stage (Proposal)

---

## 1. Introduction
Zara is a global leader in the "fast fashion" industry, known for its rapid production cycles and high-fashion aesthetic. In Malaysia, Zara’s online platform serves as a primary touchpoint for a diverse demographic of fashion-conscious consumers. However, Zara’s digital interface is famously minimalist, often prioritizing brand "mood" over standard e-commerce usability conventions. 

This project aims to analyze the current Zara Malaysia website through the lens of Human-Computer Interaction (HCI) and propose a redesigned interface that maintains the brand's premium feel while significantly improving functionality, accessibility, and user satisfaction.

## 2. Objective
The primary goals of this project are:
*   **To Improve Discoverability**: Transition from a "hidden" navigation model to a more intuitive, persistent structure.
*   **To Reduce Cognitive Load**: Simplify the search and product selection process by adhering to established UI design patterns.
*   **To Enhance Accessibility**: Ensure the platform is usable for individuals with visual impairments or motor limitations by optimizing contrast and touch targets.
*   **To Streamline the Conversion Funnel**: Minimize friction in the "Add to Bag" and checkout processes.

## 3. Problem Statement
Based on an initial heuristic evaluation of the Zara Malaysia website, several critical HCI issues were identified, justified by established design principles and usability research:

1.  **Hidden Navigation (Menu Accessibility)**: The website relies almost entirely on a hamburger menu even on desktop resolutions. This obscures major categories and reduces **content discoverability** by significantly increasing the **interaction cost** (NN/g, 2016).
2.  **Non-Standard Search Interaction**: There is no persistent search bar. This violates the principle of **Consistency and Standards** (Nielsen’s Heuristic #4), as users expect a visible search input in the header of e-commerce sites.
3.  **Friction in Product Selection**: Size options are hidden until a user clicks the "ADD" button. This creates a "dead-end" for users whose sizes are out of stock, violating the goal of minimizing **Cognitive Load** and providing **Immediate Feedback** (Sweller, 1988).
4.  **Low Visual Contrast**: The minimalist design uses light grey text on white backgrounds, failing the **WCAG 2.1 Level AA** standards which require a contrast ratio of at least 4.5:1 for readability.
5.  **Unclear Terminology & CTAs**: The use of "Process Order" instead of standard terms like "Checkout" violates the **Match between system and the real world** (Nielsen’s Heuristic #2).
6.  **Absence of Checkout Progress Indicators**: The flow lacks a visual tracker. This violates **Visibility of System Status** (Nielsen’s Heuristic #1) and increases user anxiety, a primary driver for cart abandonment (Baymard Institute, 2023).
7.  **Poor "No Results" Search Handling**: Failing to provide a clear "No results found" message violates **Error Recovery** (Nielsen’s Heuristic #9), leaving users confused about the system state.
8.  **Non-Standard Mobile Responsiveness**: The mobile site violates **Touch Target Size** standards. Apple’s Human Interface Guidelines (HIG) and W3C recommend a minimum of **44x44 points** to prevent "fat-finger" errors and improve accessibility.

## 4. Proposed Solution
The proposed redesign will focus on the following core enhancements:
*   **Persistent Top-Level Navigation**: Based on NN/g research, we will introduce visible horizontal navigation to improve discoverability.
*   **Standardized Search Bar**: Implementing a persistent search field to align with user expectations and standards.
*   **Contextual Feedback & Size Selection**: Showing size options immediately to reduce interaction cost.
*   **Accessibility Optimization**: Adjusting the color palette to meet WCAG 2.1 contrast standards.
*   **Checkout Progress Tracker**: Implementing a step-by-step breadcrumb bar to satisfy the "Visibility of System Status" heuristic.
*   **Helpful Empty States**: Adding clear error messaging and recovery paths for failed searches.
*   **Adaptive Mobile-First Design**: Developing a responsive layout with 44x44px minimum touch targets as per Apple HIG.
*   **Interactive Prototyping**: We will develop a high-fidelity prototype (using Figma) to demonstrate these features.

## 5. First Plan of Workload Distribution
Per the assignment requirements for a team of four, the workload is distributed to ensure coverage of all "Second Stage" usability engineering activities:

| Team Member | Role | Key Responsibilities |
| :--- | :--- | :--- |
| **[Name 1]** | **Project Leader / UX Researcher** | Stakeholder Analysis, User Profiling (Stage 1), Project Management, Final Documentation Compilation. |
| **[Name 2]** | **UI Designer** | Style Guide Development, Parallel Design (Stage 3), High-Fidelity Prototyping in Figma/Adobe XD. |
| **[Name 3]** | **Interaction Analyst** | Data Gathering (Interviews/Surveys), Task Analysis (Stage 1), Heuristic Evaluation (Stage 4). |
| **[Name 4]** | **Usability Engineer** | Competitive Analysis (Stage 2), Identifying Usability Goals, Formative Evaluation/Usability Testing (Stage 4). |

## 6. References
*   Apple Inc. (2023). *Human Interface Guidelines: Buttons and Controls*. 
*   Baymard Institute. (2023). *Checkout Optimization: 48 Design Guidelines for a Better User Experience*.
*   Nielsen, J. (1994). *10 Usability Heuristics for User Interface Design*. Nielsen Norman Group.
*   Nielsen Norman Group. (2016). *Hamburger Menus and Hidden Navigation Hurt UX Metrics*.
*   Sweller, J. (1988). *Cognitive Load During Problem Solving: Effects on Learning*. Cognitive Science.
*   W3C. (2018). *Web Content Accessibility Guidelines (WCAG) 2.1*.
