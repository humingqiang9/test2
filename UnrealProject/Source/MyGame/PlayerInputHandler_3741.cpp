// PlayerInputHandler.cpp
#include "PlayerInputHandler.h"
#include "GameFramework/Character.h"
#include "GameFramework/Controller.h"
#include "EnhancedInputComponent.h"
#include "EnhancedInputSubsystems.h"
#include "InputAction.h"
#include "Engine/World.h"

APlayerInputHandler::APlayerInputHandler()
{
	// Set this controller to call Tick() every frame
	PrimaryActorTick.bCanEverTick = true;
}

void APlayerInputHandler::BeginPlay()
{
	Super::BeginPlay();

	// Get the player controller
	APlayerController* PlayerController = GetWorld()->GetFirstPlayerController();
	if (PlayerController)
	{
		// Add enhanced input local player subsystem
		if (UEnhancedInputLocalPlayerSubsystem* Subsystem = ULocalPlayer::GetSubsystem<UEnhancedInputLocalPlayerSubsystem>(PlayerController->GetLocalPlayer()))
		{
			// Add the mapping context
			// Note: You would typically add your input mapping context here
			// Subsystem->AddMappingContext(MyInputMappingContext, 0);
		}
	}
}

void APlayerInputHandler::SetupInputComponent()
{
	Super::SetupInputComponent();

	// Cast the input component to enhanced input component
	if (UEnhancedInputComponent* EnhancedInputComponent = Cast<UEnhancedInputComponent>(InputComponent))
	{
		// Bind actions to functions
		// Note: You would typically bind your input actions here
		// EnhancedInputComponent->BindAction(JumpAction, ETriggerEvent::Triggered, this, &APlayerInputHandler::HandleJump);
		// EnhancedInputComponent->BindAction(MoveAction, ETriggerEvent::Triggered, this, &APlayerInputHandler::HandleMoveForward);
		// EnhancedInputComponent->BindAction(LookAction, ETriggerEvent::Triggered, this, &APlayerInputHandler::HandleLookUp);
	}
	else
	{
		// Handle case where enhanced input is not available
		UE_LOG(LogTemp, Warning, TEXT("Enhanced input component not found. Using legacy input binding."));
		
		// Legacy input binding
		InputComponent->BindAction("Jump", IE_Pressed, this, &APlayerInputHandler::HandleJump);
		InputComponent->BindAxis("MoveForward", this, &APlayerInputHandler::HandleMoveForward);
		InputComponent->BindAxis("MoveRight", this, &APlayerInputHandler::HandleMoveRight);
		InputComponent->BindAxis("LookUp", this, &APlayerInputHandler::HandleLookUp);
		InputComponent->BindAxis("Turn", this, &APlayerInputHandler::HandleTurn);
	}
}

void APlayerInputHandler::HandleJump()
{
	// Handle jump action
	if (APawn* MyPawn = GetPawn())
	{
		MyPawn->Jump();
	}
}

void APlayerInputHandler::HandleMoveForward(float Value)
{
	// Handle forward/backward movement
	if (Value != 0.0f)
	{
		if (APawn* MyPawn = GetPawn())
		{
			// Find forward direction
			const FRotator Rotation = GetControlRotation();
			const FRotator YawRotation(0, Rotation.Yaw, 0);

			// Get forward vector
			const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::X);
			MyPawn->AddMovementInput(Direction, Value);
		}
	}
}

void APlayerInputHandler::HandleMoveRight(float Value)
{
	// Handle right/left movement
	if (Value != 0.0f)
	{
		if (APawn* MyPawn = GetPawn())
		{
			// Find right direction
			const FRotator Rotation = GetControlRotation();
			const FRotator YawRotation(0, Rotation.Yaw, 0);

			// Get right vector
			const FVector Direction = FRotationMatrix(YawRotation).GetUnitAxis(EAxis::Y);
			MyPawn->AddMovementInput(Direction, Value);
		}
	}
}

void APlayerInputHandler::HandleLookUp(float Value)
{
	// Handle looking up/down
	AddPitchInput(Value);
}

void APlayerInputHandler::HandleTurn(float Value)
{
	// Handle turning left/right
	AddYawInput(Value);
}