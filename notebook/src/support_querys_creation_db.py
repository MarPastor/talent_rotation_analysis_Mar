# %%
query_creation_db = "CREATE SCHEMA IF NOT EXISTS `db_abc` DEFAULT CHARACTER SET utf8 ;"

query_use_db = "USE `db_abc`;"

query_creation_table_employees = '''
                                CREATE TABLE IF NOT EXISTS `db_abc`.`employees` (
                                `employee_number` INT NOT NULL,
                                `age` INT NOT NULL,
                                `education` VARCHAR(45) NOT NULL,
                                `education_field` VARCHAR(45) NULL,
                                `gender` VARCHAR(45) NOT NULL,
                                `marital_status` VARCHAR(45) NULL,
                                PRIMARY KEY (`employee_number`))
                                ENGINE = InnoDB;
                                '''

query_creation_table_work_conditions = '''
                                        CREATE TABLE IF NOT EXISTS `db_abc`.`work_conditions` (
                                        `business_travel` VARCHAR(45) NOT NULL,
                                        `department` VARCHAR(45) NULL,
                                        `distance_from_home` INT NOT NULL,
                                        `job_role` VARCHAR(45) NOT NULL,
                                        `overtime` VARCHAR(45) NULL,
                                        `standard_hours` VARCHAR(45) NOT NULL,
                                        `stock_option_level` INT NULL,
                                        `salary` FLOAT NOT NULL,
                                        `remote_work` VARCHAR(45) NOT NULL,
                                        `percent_salary_hike` INT NOT NULL,
                                        `employee_number` INT NOT NULL,
                                        INDEX `fk_work_conditions_employees1_idx` (`employee_number` ASC) VISIBLE,
                                        PRIMARY KEY (`employee_number`),
                                        CONSTRAINT `fk_work_conditions_employees1`
                                            FOREIGN KEY (`employee_number`)
                                            REFERENCES `db_abc`.`employees` (`employee_number`)
                                            ON DELETE NO ACTION
                                            ON UPDATE NO ACTION)
                                        ENGINE = InnoDB;
                                        '''

query_creation_table_employee_satisfaction = '''
                                            CREATE TABLE IF NOT EXISTS `db_abc`.`employee_satisfaction` (
                                            `attrition` VARCHAR(45) NOT NULL,
                                            `environment_satisfaction` INT NOT NULL,
                                            `job_involvement` INT NOT NULL,
                                            `performance_rating` INT NOT NULL,
                                            `relationship_satisfaction` INT NOT NULL,
                                            `work_life_balance` INT NOT NULL,
                                            `employee_number` INT NOT NULL,
                                            INDEX `fk_employee_satisfaction_employees_idx` (`employee_number` ASC) VISIBLE,
                                            PRIMARY KEY (`employee_number`),
                                                CONSTRAINT `fk_employee_satisfaction_employees`
                                                FOREIGN KEY (`employee_number`)
                                                REFERENCES `db_abc`.`employees` (`employee_number`)
                                                ON DELETE NO ACTION
                                                ON UPDATE NO ACTION)
                                            ENGINE = InnoDB;
                                            '''

query_creation_table_work_timeline = '''
                                    CREATE TABLE IF NOT EXISTS `db_abc`.`work_timeline` (
                                    `total_working_years` INT NOT NULL,
                                    `training_last_year` INT NOT NULL,
                                    `years_at_company` INT NOT NULL,
                                    `years_since_last_promotion` INT NOT NULL,
                                    `years_with_current_manager` INT NOT NULL,
                                    `num_companies_worked` INT NOT NULL,
                                    `years_in_current_role` INT NOT NULL,
                                    `job_level` INT NOT NULL,
                                    `employee_number` INT NOT NULL,
                                    INDEX `fk_work_timeline_employees1_idx` (`employee_number` ASC) VISIBLE,
                                    PRIMARY KEY (`employee_number`),
                                        CONSTRAINT `fk_work_timeline_employees1`
                                        FOREIGN KEY (`employee_number`)
                                        REFERENCES `db_abc`.`employees` (`employee_number`)
                                        ON DELETE NO ACTION
                                        ON UPDATE NO ACTION)
                                    ENGINE = InnoDB;
                                    '''

query_insert_employees = "INSERT INTO employees (employee_number, age, education, education_field, gender, marital_status) VALUES (%s, %s, %s, %s, %s, %s)"

query_insert_work_conditions = "INSERT INTO work_conditions (business_travel, department, distance_from_home, job_role, overtime, standard_hours, stock_option_level, salary, remote_work, percent_salary_hike, employee_number) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"

query_insert_employee_satisfaction = "INSERT INTO employee_satisfaction (attrition, environment_satisfaction, job_involvement, performance_rating, relationship_satisfaction, work_life_balance, employee_number) VALUES (%s, %s, %s, %s, %s, %s, %s)"

query_insert_work_timeline = "INSERT INTO work_timeline (total_working_years, training_last_year, years_at_company, years_since_last_promotion, years_with_current_manager, num_companies_worked, years_in_current_role, job_level, employee_number) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
# %%
