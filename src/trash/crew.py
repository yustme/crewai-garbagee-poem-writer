from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai.tools import BaseTool
from mcp import StdioServerParameters 
from crewai_tools import MCPServerAdapter
import os

@CrewBase
class Trash():
    """Trash crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def calendar_expert(self) -> Agent:
        return Agent(
            config=self.agents_config['calendar_expert'],
            verbose=True,
            tools=self.get_calendar_tools()
        )
        
    @agent
    def poem_writer(self) -> Agent:
        return Agent(
            config=self.agents_config['poem_writer'],
            verbose=True,
        )
        
    @agent
    def poem_corrector(self) -> Agent:
        return Agent(
            config=self.agents_config['poem_corrector'],
            verbose=True,
            allow_delegation=True
        )

    @task
    def calendar_task(self) -> Task:
        return Task(
            config=self.tasks_config['calendar_task'],
            agent=self.calendar_expert()
        )
    
    @task
    def poem_task(self) -> Task:
        return Task(
            config=self.tasks_config['poem_task'],
            agent=self.poem_writer()
        )
    
    @task
    def poem_corrector_task(self) -> Task:
        return Task(
            config=self.tasks_config['poem_corrector_task'],
            agent=self.poem_writer()
        )
        
    @crew
    def crew(self) -> Crew:
        """Creates the Trash crew"""

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True
        )
    
    def get_calendar_tools(self) -> List[BaseTool]:
        params = StdioServerParameters(
            command="npx",
            args=[
                '@cocal/google-calendar-mcp'
            ],
            env={"UV_PYTHON": "3.12", "GOOGLE_OAUTH_CREDENTIALS": os.getenv('GOOGLE_OAUTH_CREDENTIALS')},
        )
        mcp_server_adapter = MCPServerAdapter(params)
        return list(mcp_server_adapter.tools)

