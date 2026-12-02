<img src="assets/banners/obsidian-engineering.svg" width="840" alt="Richard Rocha. Java Back-end, AI-Driven Engineering, FDE Aspirant. Building reliable software. Solving real problems. Software Engineering student in Toledo, PR, Brazil. Open to opportunities.">

[![Connect on LinkedIn](assets/icons/contact-linkedin.svg)](https://www.linkedin.com/in/richard-rocha2/) [![Richard Rocha on GitHub](assets/icons/contact-github.svg)](https://github.com/rocharichard061) [![Visit the personal portfolio](assets/icons/contact-portfolio.svg)](https://portfolio-ashen-iota-23.vercel.app/)

## About me

I study Software Engineering in Toledo, Brazil, and focus on Java back-end development. In MiniBank, I’m building the foundation for a Spring Boot REST API, starting with the account model, balance rules and a PostgreSQL schema. I want the rules to be easy to read in Java, test in isolation and enforce in the database where appropriate.

I use AI coding agents to explore implementation options and review my reasoning against the code. I’m also studying software architecture, automation and distributed systems. Forward Deployed Engineering is a career direction for me because it brings product discovery and software delivery together. I want to understand what a team is trying to accomplish before deciding what to build.

```java
record Profile(
    String name,
    String focus,
    String goal
) {
    static Profile richard() {
        return new Profile(
            "Richard Rocha",
            "Java back-end",
            "FDE aspirant"
        );
    }
}
```

## Featured projects

### MiniBank API

[![MiniBank API illustration showing the Java account entity and PostgreSQL schema](assets/projects/minibank.svg)](https://github.com/rocharichard061/minibank-api)

A digital wallet back-end that models account balances and checks whether a deposit or withdrawal is valid.

- **Engineering** · A JPA account entity enforces monetary precision and sufficient funds. Flyway defines the PostgreSQL schema with balance constraints and a case-insensitive unique email index. JUnit and Testcontainers cover domain behavior and repository persistence.
- **Stack** · Java 21, Spring Boot, Spring Data JPA, Hibernate, PostgreSQL, Flyway, Maven and Docker Compose.
- **Status** · In development. The account model, request validation DTO, response mapping and persistence are implemented. HTTP handlers and service-layer orchestration are pending.

[View the MiniBank API source](https://github.com/rocharichard061/minibank-api)

### Personal Portfolio

[![Personal Portfolio illustration showing a project overview and mobile prototype](assets/projects/portfolio.svg)](https://portfolio-ashen-iota-23.vercel.app/)

A Portuguese-language portfolio that makes the project work easier to explore, with a dedicated MiniBank case study and a mobile interface prototype.

- **Engineering** · Typed project data feeds the site, React Router handles project and biography routes, and Motion respects the visitor’s reduced-motion preference. The static site includes Playwright checks.
- **Stack** · React, TypeScript, Vite, CSS, Motion and Playwright.
- **Status** · Published on Vercel as a static site. The MiniBank prototype is a visual preview. The site runs independently of the back-end.

[View the portfolio source](https://github.com/rocharichard061/Portfolio) · [Explore the MiniBank case study](https://portfolio-ashen-iota-23.vercel.app/works/minibank)

## Architecture showcase

![MiniBank implementation map. Conta maps to ContaResponse via ContaMapper. ContaRepository persists Conta in PostgreSQL using JPA and Hibernate. Flyway manages the contas schema.](assets/architecture/minibank-current.svg)

The [account domain](https://github.com/rocharichard061/minibank-api/blob/main/src/main/java/com/minibank/api/domain/Conta.java) owns balance rules and uses `BigDecimal` for monetary values. The [repository](https://github.com/rocharichard061/minibank-api/blob/main/src/main/java/com/minibank/api/repository/ContaRepository.java) handles account persistence and email lookup via Spring Data JPA. The [first migration](https://github.com/rocharichard061/minibank-api/blob/main/src/main/resources/db/migration/V1__create_contas.sql) enforces database constraints on balance, account holder and email.

## Technology stack

- **Back-end** · <img src="assets/icons/java.svg" width="18" height="18" alt="Java"> <img src="assets/icons/spring.svg" width="18" height="18" alt="Spring"> <img src="assets/icons/hibernate.svg" width="18" height="18" alt="Hibernate"> <img src="assets/icons/maven.svg" width="18" height="18" alt="Maven"> Java, Spring Boot, Spring Data JPA, Hibernate and Maven.
- **Database & APIs** · <img src="assets/icons/postgresql.svg" width="18" height="18" alt="PostgreSQL"> PostgreSQL, SQL and Flyway in MiniBank. <img src="assets/icons/swagger.svg" width="18" height="18" alt="Swagger"> <img src="assets/icons/postman.svg" width="18" height="18" alt="Postman"> Swagger and Postman for API practice.
- **Infrastructure & DevOps** · <img src="assets/icons/git.svg" width="18" height="18" alt="Git"> <img src="assets/icons/docker.svg" width="18" height="18" alt="Docker"> <img src="assets/icons/linux.svg" width="18" height="18" alt="Linux"> Git and GitHub for versioning, Docker Compose for PostgreSQL, and Linux as my development environment.
- **Front-end** · <img src="assets/icons/html5.svg" width="18" height="18" alt="HTML"> <img src="assets/icons/css3.svg" width="18" height="18" alt="CSS"> <img src="assets/icons/javascript.svg" width="18" height="18" alt="JavaScript"> <img src="assets/icons/typescript.svg" width="18" height="18" alt="TypeScript"> <img src="assets/icons/react.svg" width="18" height="18" alt="React"> HTML, CSS, JavaScript, TypeScript and React in the portfolio.
- **AI & Engineering** · AI-assisted development, AI coding agents and prompt engineering in my development workflow.
- **Currently learning** · Spring Security, Mockito, AWS and software architecture. I’m deepening my JUnit practice through MiniBank and GitHub Actions through this profile.

## GitHub activity

[![Public GitHub contribution calendar, with total contributions and active days over the last 30 days](assets/animations/contributions.svg)](https://github.com/rocharichard061#js-contribution-activity-description)

![GitHub language breakdown by source bytes across owned, public project repositories](assets/animations/languages.svg)

<details>
<summary>Explore the 3D contribution graph and snake animation</summary>

![3D contribution calendar. Taller columns indicate more contributions on a given day.](assets/animations/contributions-3d.svg)

![A snake travels through the last 22 weeks of the public contribution calendar.](assets/animations/snake.svg)

</details>

The cards refresh daily from the [public contribution calendar](https://github.com/rocharichard061#js-contribution-activity-description) and GitHub’s [repository languages API](https://docs.github.com/en/rest/repos/repos#list-repository-languages). Language shares are based on source bytes from my public projects, excluding forks, archived repositories and this profile.
